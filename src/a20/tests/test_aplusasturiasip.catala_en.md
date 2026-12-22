> Using Aplusasturiasip

# Pruebas públicas AplusAsturiasIp

```catala
#[test]
declaration scope Check_AplusAsturiasIp_0:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_0:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasIp_1:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_1:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasIp_2:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_2:
  definition result.taxable_base equals $100.00
  assertion result.gross_charge = $0.22

#[test]
declaration scope Check_AplusAsturiasIp_3:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_3:
  definition result.taxable_base equals $167,129.44
  assertion result.gross_charge = $367.68

#[test]
declaration scope Check_AplusAsturiasIp_4:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_4:
  definition result.taxable_base equals $167,129.45
  assertion result.gross_charge = $367.68

#[test]
declaration scope Check_AplusAsturiasIp_5:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_5:
  definition result.taxable_base equals $167,129.46
  assertion result.gross_charge = $367.68

#[test]
declaration scope Check_AplusAsturiasIp_6:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_6:
  definition result.taxable_base equals $167,229.45
  assertion result.gross_charge = $368.01

#[test]
declaration scope Check_AplusAsturiasIp_7:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_7:
  definition result.taxable_base equals $334,252.87
  assertion result.gross_charge = $919.19

#[test]
declaration scope Check_AplusAsturiasIp_8:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_8:
  definition result.taxable_base equals $334,252.88
  assertion result.gross_charge = $919.19

#[test]
declaration scope Check_AplusAsturiasIp_9:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_9:
  definition result.taxable_base equals $334,252.89
  assertion result.gross_charge = $919.19

#[test]
declaration scope Check_AplusAsturiasIp_10:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_10:
  definition result.taxable_base equals $334,352.88
  assertion result.gross_charge = $919.75

#[test]
declaration scope Check_AplusAsturiasIp_11:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_11:
  definition result.taxable_base equals $668,499.74
  assertion result.gross_charge = $2,790.97

#[test]
declaration scope Check_AplusAsturiasIp_12:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_12:
  definition result.taxable_base equals $668,499.75
  assertion result.gross_charge = $2,790.97

#[test]
declaration scope Check_AplusAsturiasIp_13:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_13:
  definition result.taxable_base equals $668,499.76
  assertion result.gross_charge = $2,790.97

#[test]
declaration scope Check_AplusAsturiasIp_14:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_14:
  definition result.taxable_base equals $668,599.75
  assertion result.gross_charge = $2,791.99

#[test]
declaration scope Check_AplusAsturiasIp_15:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_15:
  definition result.taxable_base equals $1,336,999.50
  assertion result.gross_charge = $9,609.67

#[test]
declaration scope Check_AplusAsturiasIp_16:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_16:
  definition result.taxable_base equals $1,336,999.51
  assertion result.gross_charge = $9,609.67

#[test]
declaration scope Check_AplusAsturiasIp_17:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_17:
  definition result.taxable_base equals $1,336,999.52
  assertion result.gross_charge = $9,609.67

#[test]
declaration scope Check_AplusAsturiasIp_18:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_18:
  definition result.taxable_base equals $1,337,099.51
  assertion result.gross_charge = $9,611.15

#[test]
declaration scope Check_AplusAsturiasIp_19:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_19:
  definition result.taxable_base equals $2,673,999.00
  assertion result.gross_charge = $29,397.26

#[test]
declaration scope Check_AplusAsturiasIp_20:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_20:
  definition result.taxable_base equals $2,673,999.01
  assertion result.gross_charge = $29,397.26

#[test]
declaration scope Check_AplusAsturiasIp_21:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_21:
  definition result.taxable_base equals $2,673,999.02
  assertion result.gross_charge = $29,397.26

#[test]
declaration scope Check_AplusAsturiasIp_22:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_22:
  definition result.taxable_base equals $2,674,099.01
  assertion result.gross_charge = $29,399.23

#[test]
declaration scope Check_AplusAsturiasIp_23:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_23:
  definition result.taxable_base equals $5,347,998.02
  assertion result.gross_charge = $82,075.04

#[test]
declaration scope Check_AplusAsturiasIp_24:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_24:
  definition result.taxable_base equals $5,347,998.03
  assertion result.gross_charge = $82,075.05

#[test]
declaration scope Check_AplusAsturiasIp_25:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_25:
  definition result.taxable_base equals $5,347,998.04
  assertion result.gross_charge = $82,075.05

#[test]
declaration scope Check_AplusAsturiasIp_26:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_26:
  definition result.taxable_base equals $5,348,098.03
  assertion result.gross_charge = $82,077.53

#[test]
declaration scope Check_AplusAsturiasIp_27:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_27:
  definition result.taxable_base equals $10,695,996.05
  assertion result.gross_charge = $214,705.40

#[test]
declaration scope Check_AplusAsturiasIp_28:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_28:
  definition result.taxable_base equals $10,695,996.06
  assertion result.gross_charge = $214,705.40

#[test]
declaration scope Check_AplusAsturiasIp_29:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_29:
  definition result.taxable_base equals $10,695,996.07
  assertion result.gross_charge = $214,705.40

#[test]
declaration scope Check_AplusAsturiasIp_30:
  output result scope Aplusasturiasip.AplusAsturiasIp

scope Check_AplusAsturiasIp_30:
  definition result.taxable_base equals $10,696,096.06
  assertion result.gross_charge = $214,708.40
```
