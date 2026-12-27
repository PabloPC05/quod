> Using Capital_gains_rules_2025

# Oracle ciego 2025: arts. 33 a 35 LIRPF

Frontera `u = $0.00` para distinguir ganancia y pérdida patrimonial (arts. 33.1 y 34.1).
Se contrasta el valor de transmisión que produce `u - $0.01`, `u` y `u + $0.01`, además
del punto `0`, manteniendo un valor de adquisición de $1,000.00.

```catala
#[test]
declaration scope CapitalGainMinusCent_Oracle:
  output result scope Capital_gains_rules_2025.CapitalGainOrLoss2025

scope CapitalGainMinusCent_Oracle:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $999.99
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $999.99
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = -$0.01
```

```catala
#[test]
declaration scope CapitalGainZero_Oracle:
  output result scope Capital_gains_rules_2025.CapitalGainOrLoss2025

scope CapitalGainZero_Oracle:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $1,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $1,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $0.00
```

```catala
#[test]
declaration scope CapitalGainPlusCent_Oracle:
  output result scope Capital_gains_rules_2025.CapitalGainOrLoss2025

scope CapitalGainPlusCent_Oracle:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $1,000.01
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $1,000.01
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $0.01
```

```catala
#[test]
declaration scope CapitalGainPointZero_Oracle:
  output result scope Capital_gains_rules_2025.CapitalGainOrLoss2025

scope CapitalGainPointZero_Oracle:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $1,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $1,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $0.00
```
