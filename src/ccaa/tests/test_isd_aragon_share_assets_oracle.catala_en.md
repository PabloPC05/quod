> Using Isd_aragon_share_assets

# W8-AR-07 · ISD 2026 · Aragón · Participaciones · exención y afectación · Oracle

Se prueban la participación individual del 5 %, la familiar del 20 % o del 10 % en Aragón y la dirección en ambos períodos. El grupo hasta cuarto grado y los beneficios del ejercicio y diez anteriores llegan agregados. La tesorería exige cinco años sin reparto y los dividendos computan desde el 90 %.

## Participación individual y grupo familiar

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsIndividualZero_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsIndividualZero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsIndividualBelow_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsIndividualBelow_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsIndividualEqual_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsIndividualEqual_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsIndividualAbove_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsIndividualAbove_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsAragonZero_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsAragonZero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsAragonBelow_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsAragonBelow_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0999
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsAragonEqual_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsAragonEqual_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsAragonAbove_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsAragonAbove_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1001
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsGeneralZero_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsGeneralZero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsGeneralLocalOnly_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsGeneralLocalOnly_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsGeneralBelow_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsGeneralBelow_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1999
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsGeneralEqual_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsGeneralEqual_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsGeneralAbove_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsGeneralAbove_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2001
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

## Dirección, medios acreditados y prueba en contrario

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsPreviousPeriod_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsPreviousPeriod_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals false
  definition result.direction_test_previous equals true
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsBothPeriods_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsBothPeriods_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals true
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsNoDirection_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsNoDirection_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals false
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsRebutted_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsRebutted_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals false
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
```

## Valor neto afecto y límite del patrimonio neto

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsNegative_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsNegative_Oracle:
  definition result.share_value equals -$0.01
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsZero_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsZero_Oracle:
  definition result.share_value equals $0.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsCent_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsCent_Oracle:
  definition result.share_value equals $0.01
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.005
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsZeroEquity_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsZeroEquity_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $0.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.qualifying_share_value = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsNegativeEquity_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsNegativeEquity_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals -$0.01
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.qualifying_share_value = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsExcessDebt_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsExcessDebt_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $650.01
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsUnequalEquity_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsUnequalEquity_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $800.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 625.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsCapped_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsCapped_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $1,150.01
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 1000.0
```

## 500 netos más 40 de beneficio ordinario y hasta 60 de dividendos

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsDividendZero_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsDividendZero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $120.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $40.00
  definition result.undistributed_qualifying_dividends equals $60.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 540.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsDividendBelow_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsDividendBelow_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $120.00
  definition result.qualifying_dividend_share equals 0.8999
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $40.00
  definition result.undistributed_qualifying_dividends equals $60.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 540.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsDividendEqual_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsDividendEqual_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $120.00
  definition result.qualifying_dividend_share equals 0.9
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $40.00
  definition result.undistributed_qualifying_dividends equals $60.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 600.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsDividendAbove_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsDividendAbove_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $120.00
  definition result.qualifying_dividend_share equals 0.9001
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $40.00
  definition result.undistributed_qualifying_dividends equals $60.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 600.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsFinancialLimit_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsFinancialLimit_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $75.00
  definition result.qualifying_dividend_share equals 0.9
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $40.00
  definition result.undistributed_qualifying_dividends equals $60.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 575.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsDistribution_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsDistribution_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $120.00
  definition result.qualifying_dividend_share equals 0.9
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $40.00
  definition result.undistributed_qualifying_dividends equals $60.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```

```catala
#[test]
declaration scope Test_AragonIsdShareAssetsOutsideWindow_Oracle:
  result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssetsOutsideWindow_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $650.00
  definition result.activity_debts equals $150.00
  definition result.net_equity equals $1,000.00
  definition result.qualifying_financial_assets equals $120.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 500.0
```
