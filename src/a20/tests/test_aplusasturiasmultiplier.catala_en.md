> Using Aplusasturiasmultiplier

# Pruebas públicas AplusAsturiasMultiplier

```catala
#[test]
declaration scope Check_AplusAsturiasMultiplier_0:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_0:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $0.00
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.0
  assertion result.tax_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_1:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_1:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $0.00
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.0
  assertion result.tax_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_2:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_2:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $0.01
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.0
  assertion result.tax_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_3:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_3:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $402,678.10
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.0
  assertion result.tax_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_4:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_4:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $402,678.11
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.0
  assertion result.tax_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_5:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_5:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $402,678.12
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.02
  assertion result.tax_charge = $2.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_6:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_6:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $2,007,380.42
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.02
  assertion result.tax_charge = $2.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_7:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_7:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $2,007,380.43
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.02
  assertion result.tax_charge = $2.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_8:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_8:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $2,007,380.44
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.03
  assertion result.tax_charge = $3.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_9:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_9:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $4,020,770.97
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.03
  assertion result.tax_charge = $3.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_10:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_10:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $4,020,770.98
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.03
  assertion result.tax_charge = $3.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_11:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_11:
  definition result.acquisition equals 1
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $4,020,770.99
  definition result.national_multiplier equals 1.1
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 0.04
  assertion result.tax_charge = $4.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_12:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_12:
  definition result.acquisition equals 2
  definition result.kinship_group equals 1
  definition result.prior_wealth equals $0.00
  definition result.national_multiplier equals 1.2
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 1.2
  assertion result.tax_charge = $120.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_13:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_13:
  definition result.acquisition equals 1
  definition result.kinship_group equals 2
  definition result.prior_wealth equals $0.00
  definition result.national_multiplier equals 1.2
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 1.2
  assertion result.tax_charge = $120.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_14:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_14:
  definition result.acquisition equals 1
  definition result.kinship_group equals 3
  definition result.prior_wealth equals $0.00
  definition result.national_multiplier equals 1.2
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 1.2
  assertion result.tax_charge = $120.00

#[test]
declaration scope Check_AplusAsturiasMultiplier_15:
  output result scope Aplusasturiasmultiplier.AplusAsturiasMultiplier

scope Check_AplusAsturiasMultiplier_15:
  definition result.acquisition equals 1
  definition result.kinship_group equals 4
  definition result.prior_wealth equals $0.00
  definition result.national_multiplier equals 1.2
  definition result.gross_charge equals $100.00
  assertion result.multiplier = 1.2
  assertion result.tax_charge = $120.00
```
