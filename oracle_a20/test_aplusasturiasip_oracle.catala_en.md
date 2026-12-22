> Using Aplusasturiasip

```catala
#[test]
declaration scope Oracle_AplusAsturiasIp_1:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_1:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusAsturiasIp_2:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_2:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusAsturiasIp_3:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_3:
  definition result.taxable_base equals $123.45
  assertion result.gross_charge = $0.27

#[test]
declaration scope Oracle_AplusAsturiasIp_4:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_4:
  definition result.taxable_base equals $167129.44
  assertion result.gross_charge = $367.68

#[test]
declaration scope Oracle_AplusAsturiasIp_5:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_5:
  definition result.taxable_base equals $167129.45
  assertion result.gross_charge = $367.68

#[test]
declaration scope Oracle_AplusAsturiasIp_6:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_6:
  definition result.taxable_base equals $167129.46
  assertion result.gross_charge = $367.68

#[test]
declaration scope Oracle_AplusAsturiasIp_7:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_7:
  definition result.taxable_base equals $167252.90
  assertion result.gross_charge = $368.09

#[test]
declaration scope Oracle_AplusAsturiasIp_8:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_8:
  definition result.taxable_base equals $334252.87
  assertion result.gross_charge = $919.19

#[test]
declaration scope Oracle_AplusAsturiasIp_9:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_9:
  definition result.taxable_base equals $334252.88
  assertion result.gross_charge = $919.19

#[test]
declaration scope Oracle_AplusAsturiasIp_10:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_10:
  definition result.taxable_base equals $334252.89
  assertion result.gross_charge = $919.19

#[test]
declaration scope Oracle_AplusAsturiasIp_11:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_11:
  definition result.taxable_base equals $334376.33
  assertion result.gross_charge = $919.88

#[test]
declaration scope Oracle_AplusAsturiasIp_12:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_12:
  definition result.taxable_base equals $668499.74
  assertion result.gross_charge = $2790.97

#[test]
declaration scope Oracle_AplusAsturiasIp_13:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_13:
  definition result.taxable_base equals $668499.75
  assertion result.gross_charge = $2790.97

#[test]
declaration scope Oracle_AplusAsturiasIp_14:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_14:
  definition result.taxable_base equals $668499.76
  assertion result.gross_charge = $2790.97

#[test]
declaration scope Oracle_AplusAsturiasIp_15:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_15:
  definition result.taxable_base equals $668623.20
  assertion result.gross_charge = $2792.23

#[test]
declaration scope Oracle_AplusAsturiasIp_16:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_16:
  definition result.taxable_base equals $1336999.50
  assertion result.gross_charge = $9609.67

#[test]
declaration scope Oracle_AplusAsturiasIp_17:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_17:
  definition result.taxable_base equals $1336999.51
  assertion result.gross_charge = $9609.67

#[test]
declaration scope Oracle_AplusAsturiasIp_18:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_18:
  definition result.taxable_base equals $1336999.52
  assertion result.gross_charge = $9609.67

#[test]
declaration scope Oracle_AplusAsturiasIp_19:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_19:
  definition result.taxable_base equals $1337122.96
  assertion result.gross_charge = $9611.50

#[test]
declaration scope Oracle_AplusAsturiasIp_20:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_20:
  definition result.taxable_base equals $2673999.00
  assertion result.gross_charge = $29397.26

#[test]
declaration scope Oracle_AplusAsturiasIp_21:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_21:
  definition result.taxable_base equals $2673999.01
  assertion result.gross_charge = $29397.26

#[test]
declaration scope Oracle_AplusAsturiasIp_22:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_22:
  definition result.taxable_base equals $2673999.02
  assertion result.gross_charge = $29397.26

#[test]
declaration scope Oracle_AplusAsturiasIp_23:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_23:
  definition result.taxable_base equals $2674122.46
  assertion result.gross_charge = $29399.69

#[test]
declaration scope Oracle_AplusAsturiasIp_24:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_24:
  definition result.taxable_base equals $5347998.02
  assertion result.gross_charge = $82075.04

#[test]
declaration scope Oracle_AplusAsturiasIp_25:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_25:
  definition result.taxable_base equals $5347998.03
  assertion result.gross_charge = $82075.05

#[test]
declaration scope Oracle_AplusAsturiasIp_26:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_26:
  definition result.taxable_base equals $5347998.04
  assertion result.gross_charge = $82075.05

#[test]
declaration scope Oracle_AplusAsturiasIp_27:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_27:
  definition result.taxable_base equals $5348121.48
  assertion result.gross_charge = $82078.11

#[test]
declaration scope Oracle_AplusAsturiasIp_28:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_28:
  definition result.taxable_base equals $10695996.05
  assertion result.gross_charge = $214705.40

#[test]
declaration scope Oracle_AplusAsturiasIp_29:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_29:
  definition result.taxable_base equals $10695996.06
  assertion result.gross_charge = $214705.40

#[test]
declaration scope Oracle_AplusAsturiasIp_30:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_30:
  definition result.taxable_base equals $10695996.07
  assertion result.gross_charge = $214705.40

#[test]
declaration scope Oracle_AplusAsturiasIp_31:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Oracle_AplusAsturiasIp_31:
  definition result.taxable_base equals $10696119.51
  assertion result.gross_charge = $214709.10
```
