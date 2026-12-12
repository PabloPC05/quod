> Using Capital_gains_rules

# Tests de frontera del Coder — Bloque 0 (B0-A y B0-B), art. 37.1.b) LIRPF

Caso base: el 10 % de una sociedad con 1.000.000,00 de patrimonio neto y 200.000,00 de promedio de
resultados. Las entradas ya prorrateadas son `net_equity_value = $100,000.00` y
`three_year_average_results = $20,000.00` (capitalizado al 20 %: 100.000,00), así que el suelo es
`u = $100,000.00`. Valor de adquisición del transmitente: 50.000,00.

| Umbral `u` | Precepto | Puntos |
| :--- | :--- | :--- |
| `$100,000.00` | art. 37.1.b), párrafos segundo a quinto | `$0`, `$99,999.99`, `$100,000.00`, `$100,000.01` |


```catala
#[test]
declaration scope Test_B0_Floor_Price_Zero:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Floor_Price_Zero:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $0
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $50,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

```catala
#[test]
declaration scope Test_B0_Floor_Price_Below:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Floor_Price_Below:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $99,999.99
  definition result.isd_transmission_value equals $99,999.99
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $50,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

```catala
#[test]
declaration scope Test_B0_Floor_Price_At:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Floor_Price_At:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $100,000.00
  definition result.isd_transmission_value equals $100,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $50,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

```catala
#[test]
declaration scope Test_B0_Floor_Price_Above:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Floor_Price_Above:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $100,000.01
  definition result.isd_transmission_value equals $100,000.01
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $50,000.01
  assertion result.acquirer_acquisition_amount = Present content $100,000.01
```

Con el total de la sociedad en lugar de la parte transmitida (`$1,000,000.00`), el suelo
absorbe cualquier precio inferior: los dos casos siguientes documentan el error silencioso que el
contrato corregido evita (mismo resultado con precios distintos).


```catala
#[test]
declaration scope Test_B0_Company_Total_Price_Low:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Company_Total_Price_Low:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $100,000.00
  definition result.isd_transmission_value equals $100,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $1,000,000.00
  definition result.three_year_average_results equals $200,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $950,000.00
  assertion result.acquirer_acquisition_amount = Present content $1,000,000.00
```

```catala
#[test]
declaration scope Test_B0_Company_Total_Price_High:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Company_Total_Price_High:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $900,000.00
  definition result.isd_transmission_value equals $900,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $1,000,000.00
  definition result.three_year_average_results equals $200,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $950,000.00
  assertion result.acquirer_acquisition_amount = Present content $1,000,000.00
```

```catala
#[test]
declaration scope Test_B0_Capitalization_Prevails:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Capitalization_Prevails:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $100,000.00
  definition result.isd_transmission_value equals $100,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $80,000.00
  definition result.three_year_average_results equals $25,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $75,000.00
  assertion result.acquirer_acquisition_amount = Present content $125,000.00
```

```catala
#[test]
declaration scope Test_B0_Transmitter_Expenses_Not_Passed:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Transmitter_Expenses_Not_Passed:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $120,000.00
  definition result.isd_transmission_value equals $120,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $68,000.00
  assertion result.acquirer_acquisition_amount = Present content $120,000.00
```

```catala
#[test]
declaration scope Test_B0_Independent_Parties_Evidence:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Independent_Parties_Evidence:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $60,000.00
  definition result.isd_transmission_value equals $60,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals true
  assertion result.capital_gain_or_loss = $10,000.00
  assertion result.acquirer_acquisition_amount = Present content $60,000.00
```

```catala
#[test]
declaration scope Test_B0_Negative_Average_Results:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Negative_Average_Results:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $10,000.00
  definition result.isd_transmission_value equals $10,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals -$5,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $50,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

```catala
#[test]
declaration scope Test_B0_Listed_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Listed_Absent:
  definition result.asset_kind equals ListedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $70,000.00
  definition result.isd_transmission_value equals $70,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $20,000.00
  assertion result.acquirer_acquisition_amount = Absent
```

```catala
#[test]
declaration scope Test_B0_Other_Asset_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Other_Asset_Absent:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $70,000.00
  definition result.isd_transmission_value equals $70,000.00
  definition result.normal_market_value equals $1.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $20,000.00
  assertion result.acquirer_acquisition_amount = Absent
```

```catala
#[test]
declaration scope Test_B0_Lucrative_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_Lucrative_Absent:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Lucrative
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $70,000.00
  definition result.isd_transmission_value equals $70,000.00
  definition result.normal_market_value equals $70,000.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $20,000.00
  assertion result.acquirer_acquisition_amount = Absent
```

```catala
#[test]
declaration scope Test_B0_No_Transmission_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_B0_No_Transmission_Absent:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals false
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $70,000.00
  definition result.isd_transmission_value equals $70,000.00
  definition result.normal_market_value equals $70,000.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $70,000.00
  assertion result.acquirer_acquisition_amount = Absent
```
