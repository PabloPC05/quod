> Using Navarre_capital_gains_specifics

# Tests (Oracle) — W2-NA-19

Oracle ciego de los resultados del artículo 43 de la Ley Foral del IRPF de Navarra. Casos calculados
manualmente desde `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, art. 43, con la interfaz congelada
en `docs/wave2_backlog/navarra.json`.

La letra a) toma el mayor entre cotización y precio pactado. La letra b) impone como mínimo el mayor
entre patrimonio neto y capitalización al 20 % del promedio de resultados. La letra d) toma el mayor
entre nominal más prima y valor de mercado aportado. La letra g) compara indemnización y valor de
adquisición correspondiente al daño; los resultados negativos conservan su signo. La letra l) reduce
el valor de adquisición según los años sin rendimientos inmobiliarios. El artículo 43.2 contiene FIFO,
pero la interfaz congelada no expone una lista de títulos; por ello no se inventan entradas para esa
regla.

```catala
#[test]
declaration scope Test_Navarre_W2NA19_Listed_Quoted_Price_Controls:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_Listed_Quoted_Price_Controls:
  definition result.capital_gain_valuation_case equals ListedSecurity
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $1,000.00
  definition result.agreed_price equals $1,100.00
  definition result.net_equity_value equals $0.00
  definition result.average_profits_last_three_years equals $0.00
  definition result.liquidation_value equals $0.00
  definition result.nominal_value_received equals $0.00
  definition result.share_premium_received equals $0.00
  definition result.market_value_contributed_asset equals $0.00
  definition result.insurance_compensation equals $0.00
  definition result.damaged_part_of_acquisition_value equals $0.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  assertion result.specific_transmission_value = $1,100.00

#[test]
declaration scope Test_Navarre_W2NA19_Unlisted_Net_Equity_Floor:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_Unlisted_Net_Equity_Floor:
  definition result.capital_gain_valuation_case equals UnlistedSecurityWithoutIndependentMarketProof
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0.00
  definition result.agreed_price equals $100,000.00
  definition result.net_equity_value equals $120,000.00
  definition result.average_profits_last_three_years equals $20,000.00
  definition result.liquidation_value equals $0.00
  definition result.nominal_value_received equals $0.00
  definition result.share_premium_received equals $0.00
  definition result.market_value_contributed_asset equals $0.00
  definition result.insurance_compensation equals $0.00
  definition result.damaged_part_of_acquisition_value equals $0.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  # Capitalización: 20.000 / 20% = 100.000; el mayor mínimo es 120.000.
  assertion result.specific_transmission_value = $120,000.00

#[test]
declaration scope Test_Navarre_W2NA19_Unlisted_Capitalization_Floor:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_Unlisted_Capitalization_Floor:
  definition result.capital_gain_valuation_case equals UnlistedSecurityWithoutIndependentMarketProof
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0.00
  definition result.agreed_price equals $90,000.00
  definition result.net_equity_value equals $80,000.00
  definition result.average_profits_last_three_years equals $20,000.00
  definition result.liquidation_value equals $0.00
  definition result.nominal_value_received equals $0.00
  definition result.share_premium_received equals $0.00
  definition result.market_value_contributed_asset equals $0.00
  definition result.insurance_compensation equals $0.00
  definition result.damaged_part_of_acquisition_value equals $0.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  # Capitalización: 20.000 / 20% = 100.000, superior al patrimonio neto de 80.000.
  assertion result.specific_transmission_value = $100,000.00

#[test]
declaration scope Test_Navarre_W2NA19_Collective_Investment_Liquidation_Value:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_Collective_Investment_Liquidation_Value:
  definition result.capital_gain_valuation_case equals CollectiveInvestment
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0.00
  definition result.agreed_price equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.average_profits_last_three_years equals $0.00
  definition result.collective_investment_is_redemption equals true
  definition result.liquidation_value equals $15,000.00
  definition result.nominal_value_received equals $0.00
  definition result.share_premium_received equals $0.00
  definition result.market_value_contributed_asset equals $0.00
  definition result.insurance_compensation equals $0.00
  definition result.damaged_part_of_acquisition_value equals $0.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  assertion result.specific_transmission_value = $15,000.00

#[test]
declaration scope Test_Navarre_W2NA19_NonCash_Contribution_Market_Value:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_NonCash_Contribution_Market_Value:
  definition result.capital_gain_valuation_case equals NonCashContribution
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0.00
  definition result.agreed_price equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.average_profits_last_three_years equals $0.00
  definition result.liquidation_value equals $0.00
  definition result.nominal_value_received equals $100,000.00
  definition result.share_premium_received equals $10,000.00
  definition result.market_value_contributed_asset equals $130,000.00
  definition result.insurance_compensation equals $0.00
  definition result.damaged_part_of_acquisition_value equals $0.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  assertion result.specific_transmission_value = $130,000.00

#[test]
declaration scope Test_Navarre_W2NA19_Damaged_Asset_Negative_Gain:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_Damaged_Asset_Negative_Gain:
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
  definition result.insurance_compensation equals $20,000.00
  definition result.damaged_part_of_acquisition_value equals $50,000.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  assertion result.specific_capital_gain = -$30,000.00

#[test]
declaration scope Test_Navarre_W2NA19_Negative_Money_Preserved:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_Negative_Money_Preserved:
  definition result.capital_gain_valuation_case equals Other
  definition result.collective_investment_is_redemption equals false
  definition result.years_without_real_estate_income equals 0
  definition result.quoted_price_at_transmission equals $0.00
  definition result.agreed_price equals -$1.00
  definition result.net_equity_value equals $0.00
  definition result.average_profits_last_three_years equals $0.00
  definition result.liquidation_value equals $0.00
  definition result.nominal_value_received equals $0.00
  definition result.share_premium_received equals $0.00
  definition result.market_value_contributed_asset equals $0.00
  definition result.insurance_compensation equals -$1.00
  definition result.damaged_part_of_acquisition_value equals $0.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $0.00
  definition result.years_of_real_right equals 1
  assertion result.specific_capital_gain = -$1.00

#[test]
declaration scope Test_Navarre_W2NA19_Zero_Real_Right_Years:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules

scope Test_Navarre_W2NA19_Zero_Real_Right_Years:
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
  definition result.insurance_compensation equals $0.00
  definition result.damaged_part_of_acquisition_value equals $0.00
  definition result.damage_compensation_did_not_increase_wealth equals false
  definition result.real_right_acquisition_value equals $10,000.00
  definition result.years_of_real_right equals 0
  assertion result.real_right_adjusted_acquisition_value = $0.00
```

```catala
#[test]
declaration scope Test_W2NA19_Proportional_Damage_Without_Wealth_Increase_Oracle:
  output result scope Navarre_capital_gains_specifics.NavarreCapitalGainsSpecificRules
scope Test_W2NA19_Proportional_Damage_Without_Wealth_Increase_Oracle:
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
