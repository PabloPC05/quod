> Using Capital_gains_rules

# Tests de frontera — arts. 33 a 37 LIRPF (W1-08)

Umbrales tomados del texto legal (los del backlog son orientativos) y cuatro puntos por umbral (`0`, `u`, `u - 0,01` / día anterior, `u + 0,01` / día siguiente):

| Umbral `u` | Precepto | Puntos probados |
| :--- | :--- | :--- |
| `$0` | art. 34.1 (ganancia frente a pérdida) y art. 33.5 (solo se bloquean pérdidas) | `-$0.01`, `$0`, `$0.01` |
| `65` años | art. 33.4.b) "mayores de 65 años" | `0`, `64`, `65`, `66` |
| `1` año | art. 33.5.e) y 33.5.g) | día de la transmisión, día siguiente, `+1 año`, `+1 año y 1 día` |
| `2` meses | art. 33.5.f) | `-2 meses`, `-2 meses y 1 día`, `+2 meses`, `+2 meses y 1 día` |

- `$0` coincide con el punto `0` de la tabla de fronteras: los dos primeros casos del art. 34.1 solo se distinguen por el signo, y `$0` no es ni ganancia ni pérdida.
- Los extremos de los plazos se redondean al día anterior cuando el día equivalente no existe en el mes de vencimiento (`Date.add_round_down` y `Date.sub_round_down`), criterio del art. 5.1 del Código Civil fijado en el ADR 001.

## 1. `CapitalGainOrLoss` — cálculo general (arts. 33.1, 34, 35, 36 y 37)

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Threshold_Zero:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Threshold_Zero:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $1,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1,000
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $0
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Threshold_Zero_Plus_One_Cent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Threshold_Zero_Plus_One_Cent:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $1,000.01
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1,000.01
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $0.01
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Threshold_Zero_Minus_One_Cent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Threshold_Zero_Minus_One_Cent:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $999.99
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $999.99
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = -$0.01
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art35_Acquisition_Components:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art35_Acquisition_Components:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $10,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $2,000
  definition result.acquisition_expenses_and_taxes equals $500
  definition result.amortizations equals $1,500
  definition result.transmission_amount equals $15,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $15,000
  definition result.transmission_expenses_and_taxes equals $300
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $3,700
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art36_Lucrative_Acquisition:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art36_Lucrative_Acquisition:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Lucrative
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000
  definition result.isd_acquisition_value equals $50,000
  definition result.acquisition_market_value equals $40,000
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $60,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $60,000
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $20,000
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art37_1a_Quotation_Prevails:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art37_1a_Quotation_Prevails:
  definition result.asset_kind equals ListedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $8,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $10,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $12,000
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $4,000
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art37_1a_Agreed_Price_Prevails:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art37_1a_Agreed_Price_Prevails:
  definition result.asset_kind equals ListedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $8,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $13,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $12,000
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $5,000
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art37_1b_Net_Equity_Prevails:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art37_1b_Net_Equity_Prevails:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $8,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $10,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $20,000
  definition result.three_year_average_results equals $2,000
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $12,000
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art37_1b_Capitalization_Prevails:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art37_1b_Capitalization_Prevails:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $8,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $10,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $20,000
  definition result.three_year_average_results equals $6,000
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $22,000
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art37_1b_Independent_Parties_Evidence:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art37_1b_Independent_Parties_Evidence:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $8,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $10,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $1,000
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $20,000
  definition result.three_year_average_results equals $6,000
  definition result.independent_parties_price_evidence equals true
  assertion result.capital_gain_or_loss = $2,000
```

```catala
#[test]
declaration scope Test_CapitalGainOrLoss_Art34_1b_No_Transmission:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_CapitalGainOrLoss_Art34_1b_No_Transmission:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals false
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $1,000
  definition result.isd_acquisition_value equals $0
  definition result.acquisition_market_value equals $0
  definition result.investment_and_improvement_costs equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.amortizations equals $0
  definition result.transmission_amount equals $1,000
  definition result.isd_transmission_value equals $0
  definition result.normal_market_value equals $5,000
  definition result.transmission_expenses_and_taxes equals $0
  definition result.quotation_value equals $0
  definition result.net_equity_value equals $0
  definition result.three_year_average_results equals $0
  definition result.independent_parties_price_evidence equals false
  assertion result.capital_gain_or_loss = $5,000
```

## 2. `Over65PrimaryResidenceExemption` — art. 33.4.b)

```catala
#[test]
declaration scope Test_Over65_Age_0:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Age_0:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 0
  definition result.dependency_situation equals NotDependent
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $0
```

```catala
#[test]
declaration scope Test_Over65_Age_64:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Age_64:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 64
  definition result.dependency_situation equals NotDependent
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $0
```

```catala
#[test]
declaration scope Test_Over65_Age_65_Exact:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Age_65_Exact:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 65
  definition result.dependency_situation equals NotDependent
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $100,000
```

```catala
#[test]
declaration scope Test_Over65_Age_66:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Age_66:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 66
  definition result.dependency_situation equals NotDependent
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $100,000
```

```catala
#[test]
declaration scope Test_Over65_Severe_Dependency:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Severe_Dependency:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 40
  definition result.dependency_situation equals SevereDependency
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $100,000
```

```catala
#[test]
declaration scope Test_Over65_Major_Dependency:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Major_Dependency:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 40
  definition result.dependency_situation equals MajorDependency
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $100,000
```

```catala
#[test]
declaration scope Test_Over65_Moderate_Dependency_Not_Exempt:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Moderate_Dependency_Not_Exempt:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 40
  definition result.dependency_situation equals ModerateDependency
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $0
```

```catala
#[test]
declaration scope Test_Over65_Not_Primary_Residence:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Not_Primary_Residence:
  definition result.is_primary_residence equals false
  definition result.taxpayer_age equals 70
  definition result.dependency_situation equals NotDependent
  definition result.capital_gain_or_loss equals $100,000
  assertion result.exempt_capital_gain = $0
```

```catala
#[test]
declaration scope Test_Over65_Loss_Not_Exempt:
  output result scope Capital_gains_rules.Over65PrimaryResidenceExemption

scope Test_Over65_Loss_Not_Exempt:
  definition result.is_primary_residence equals true
  definition result.taxpayer_age equals 70
  definition result.dependency_situation equals NotDependent
  definition result.capital_gain_or_loss equals -$5,000
  assertion result.exempt_capital_gain = $0
```

## 3. `WashSaleLossBlock` — art. 33.5.e), f) y g)

```catala
#[test]
declaration scope Test_WashSale_Loss_No_Reacquisition:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Loss_No_Reacquisition:
  definition result.asset_kind equals OtherAsset
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Absent
  definition result.homogeneous_acquisition_date equals Absent
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = -$1,000
  assertion result.deferred_capital_loss = $0
```

```catala
#[test]
declaration scope Test_WashSale_Loss_Reacquired_Same_Day:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Loss_Reacquired_Same_Day:
  definition result.asset_kind equals OtherAsset
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Present content |2026-03-01|
  definition result.homogeneous_acquisition_date equals Absent
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = -$1,000
  assertion result.deferred_capital_loss = $0
```

```catala
#[test]
declaration scope Test_WashSale_Loss_Reacquired_Next_Day:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Loss_Reacquired_Next_Day:
  definition result.asset_kind equals OtherAsset
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Present content |2026-03-02|
  definition result.homogeneous_acquisition_date equals Absent
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = $0
  assertion result.deferred_capital_loss = -$1,000
```

```catala
#[test]
declaration scope Test_WashSale_Loss_Reacquired_One_Year_Exact:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Loss_Reacquired_One_Year_Exact:
  definition result.asset_kind equals OtherAsset
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Present content |2027-03-01|
  definition result.homogeneous_acquisition_date equals Absent
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = $0
  assertion result.deferred_capital_loss = -$1,000
```

```catala
#[test]
declaration scope Test_WashSale_Loss_Reacquired_One_Year_Plus_One_Day:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Loss_Reacquired_One_Year_Plus_One_Day:
  definition result.asset_kind equals OtherAsset
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Present content |2027-03-02|
  definition result.homogeneous_acquisition_date equals Absent
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = -$1,000
  assertion result.deferred_capital_loss = $0
```

```catala
#[test]
declaration scope Test_WashSale_Listed_Homogeneous_Two_Months_Before_Exact:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Listed_Homogeneous_Two_Months_Before_Exact:
  definition result.asset_kind equals ListedSecurity
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Absent
  definition result.homogeneous_acquisition_date equals Present content |2026-01-01|
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = $0
  assertion result.deferred_capital_loss = -$1,000
```

```catala
#[test]
declaration scope Test_WashSale_Listed_Homogeneous_Before_Two_Months:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Listed_Homogeneous_Before_Two_Months:
  definition result.asset_kind equals ListedSecurity
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Absent
  definition result.homogeneous_acquisition_date equals Present content |2025-12-31|
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = -$1,000
  assertion result.deferred_capital_loss = $0
```

```catala
#[test]
declaration scope Test_WashSale_Listed_Homogeneous_Two_Months_After_Exact:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Listed_Homogeneous_Two_Months_After_Exact:
  definition result.asset_kind equals ListedSecurity
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Absent
  definition result.homogeneous_acquisition_date equals Present content |2026-05-01|
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = $0
  assertion result.deferred_capital_loss = -$1,000
```

```catala
#[test]
declaration scope Test_WashSale_Listed_Homogeneous_After_Two_Months:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Listed_Homogeneous_After_Two_Months:
  definition result.asset_kind equals ListedSecurity
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Absent
  definition result.homogeneous_acquisition_date equals Present content |2026-05-02|
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = -$1,000
  assertion result.deferred_capital_loss = $0
```

```catala
#[test]
declaration scope Test_WashSale_Unlisted_Homogeneous_Six_Months_After:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Unlisted_Homogeneous_Six_Months_After:
  definition result.asset_kind equals UnlistedSecurity
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Absent
  definition result.homogeneous_acquisition_date equals Present content |2026-09-01|
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = $0
  assertion result.deferred_capital_loss = -$1,000
```

```catala
#[test]
declaration scope Test_WashSale_Unlisted_Homogeneous_One_Year_Plus_One_Day:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Unlisted_Homogeneous_One_Year_Plus_One_Day:
  definition result.asset_kind equals UnlistedSecurity
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Absent
  definition result.homogeneous_acquisition_date equals Present content |2027-03-02|
  definition result.capital_gain_or_loss equals -$1,000
  assertion result.computed_capital_gain_or_loss = -$1,000
  assertion result.deferred_capital_loss = $0
```

```catala
#[test]
declaration scope Test_WashSale_Gain_Not_Blocked:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Gain_Not_Blocked:
  definition result.asset_kind equals OtherAsset
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Present content |2026-04-01|
  definition result.homogeneous_acquisition_date equals Absent
  definition result.capital_gain_or_loss equals $1,000
  assertion result.computed_capital_gain_or_loss = $1,000
  assertion result.deferred_capital_loss = $0
```

```catala
#[test]
declaration scope Test_WashSale_Zero_Not_Blocked:
  output result scope Capital_gains_rules.WashSaleLossBlock

scope Test_WashSale_Zero_Not_Blocked:
  definition result.asset_kind equals OtherAsset
  definition result.transfer_date equals |2026-03-01|
  definition result.reacquisition_date equals Present content |2026-04-01|
  definition result.homogeneous_acquisition_date equals Absent
  definition result.capital_gain_or_loss equals $0
  assertion result.computed_capital_gain_or_loss = $0
  assertion result.deferred_capital_loss = $0
```
