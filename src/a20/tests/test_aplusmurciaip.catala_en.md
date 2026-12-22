> Using Aplusmurciaip

# Pruebas públicas AplusMurciaIp

```catala
#[test]
declaration scope Check_AplusMurciaIp_0:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_0:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusMurciaIp_1:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_1:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusMurciaIp_2:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_2:
  definition result.taxable_base equals $100.00
  assertion result.gross_charge = $0.20

#[test]
declaration scope Check_AplusMurciaIp_3:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_3:
  definition result.taxable_base equals $167,129.44
  assertion result.gross_charge = $334.26

#[test]
declaration scope Check_AplusMurciaIp_4:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_4:
  definition result.taxable_base equals $167,129.45
  assertion result.gross_charge = $334.26

#[test]
declaration scope Check_AplusMurciaIp_5:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_5:
  definition result.taxable_base equals $167,129.46
  assertion result.gross_charge = $334.26

#[test]
declaration scope Check_AplusMurciaIp_6:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_6:
  definition result.taxable_base equals $167,229.45
  assertion result.gross_charge = $334.56

#[test]
declaration scope Check_AplusMurciaIp_7:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_7:
  definition result.taxable_base equals $334,252.87
  assertion result.gross_charge = $835.63

#[test]
declaration scope Check_AplusMurciaIp_8:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_8:
  definition result.taxable_base equals $334,252.88
  assertion result.gross_charge = $835.63

#[test]
declaration scope Check_AplusMurciaIp_9:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_9:
  definition result.taxable_base equals $334,252.89
  assertion result.gross_charge = $835.63

#[test]
declaration scope Check_AplusMurciaIp_10:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_10:
  definition result.taxable_base equals $334,352.88
  assertion result.gross_charge = $836.13

#[test]
declaration scope Check_AplusMurciaIp_11:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_11:
  definition result.taxable_base equals $668,499.74
  assertion result.gross_charge = $2,506.86

#[test]
declaration scope Check_AplusMurciaIp_12:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_12:
  definition result.taxable_base equals $668,499.75
  assertion result.gross_charge = $2,506.86

#[test]
declaration scope Check_AplusMurciaIp_13:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_13:
  definition result.taxable_base equals $668,499.76
  assertion result.gross_charge = $2,506.86

#[test]
declaration scope Check_AplusMurciaIp_14:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_14:
  definition result.taxable_base equals $668,599.75
  assertion result.gross_charge = $2,507.76

#[test]
declaration scope Check_AplusMurciaIp_15:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_15:
  definition result.taxable_base equals $1,336,999.50
  assertion result.gross_charge = $8,523.36

#[test]
declaration scope Check_AplusMurciaIp_16:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_16:
  definition result.taxable_base equals $1,336,999.51
  assertion result.gross_charge = $8,523.36

#[test]
declaration scope Check_AplusMurciaIp_17:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_17:
  definition result.taxable_base equals $1,336,999.52
  assertion result.gross_charge = $8,523.36

#[test]
declaration scope Check_AplusMurciaIp_18:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_18:
  definition result.taxable_base equals $1,337,099.51
  assertion result.gross_charge = $8,524.66

#[test]
declaration scope Check_AplusMurciaIp_19:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_19:
  definition result.taxable_base equals $2,673,999.00
  assertion result.gross_charge = $25,904.35

#[test]
declaration scope Check_AplusMurciaIp_20:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_20:
  definition result.taxable_base equals $2,673,999.01
  assertion result.gross_charge = $25,904.35

#[test]
declaration scope Check_AplusMurciaIp_21:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_21:
  definition result.taxable_base equals $2,673,999.02
  assertion result.gross_charge = $25,904.35

#[test]
declaration scope Check_AplusMurciaIp_22:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_22:
  definition result.taxable_base equals $2,674,099.01
  assertion result.gross_charge = $25,906.05

#[test]
declaration scope Check_AplusMurciaIp_23:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_23:
  definition result.taxable_base equals $5,347,998.02
  assertion result.gross_charge = $71,362.33

#[test]
declaration scope Check_AplusMurciaIp_24:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_24:
  definition result.taxable_base equals $5,347,998.03
  assertion result.gross_charge = $71,362.33

#[test]
declaration scope Check_AplusMurciaIp_25:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_25:
  definition result.taxable_base equals $5,347,998.04
  assertion result.gross_charge = $71,362.33

#[test]
declaration scope Check_AplusMurciaIp_26:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_26:
  definition result.taxable_base equals $5,348,098.03
  assertion result.gross_charge = $71,364.43

#[test]
declaration scope Check_AplusMurciaIp_27:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_27:
  definition result.taxable_base equals $10,695,996.05
  assertion result.gross_charge = $183,670.29

#[test]
declaration scope Check_AplusMurciaIp_28:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_28:
  definition result.taxable_base equals $10,695,996.06
  assertion result.gross_charge = $183,670.29

#[test]
declaration scope Check_AplusMurciaIp_29:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_29:
  definition result.taxable_base equals $10,695,996.07
  assertion result.gross_charge = $183,670.29

#[test]
declaration scope Check_AplusMurciaIp_30:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Check_AplusMurciaIp_30:
  definition result.taxable_base equals $10,696,096.06
  assertion result.gross_charge = $183,673.79
```
