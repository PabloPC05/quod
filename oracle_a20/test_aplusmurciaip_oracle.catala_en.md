> Using Aplusmurciaip

```catala
#[test]
declaration scope Oracle_AplusMurciaIp_1:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_1:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusMurciaIp_2:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_2:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusMurciaIp_3:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_3:
  definition result.taxable_base equals $123.45
  assertion result.gross_charge = $0.25

#[test]
declaration scope Oracle_AplusMurciaIp_4:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_4:
  definition result.taxable_base equals $167129.44
  assertion result.gross_charge = $334.26

#[test]
declaration scope Oracle_AplusMurciaIp_5:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_5:
  definition result.taxable_base equals $167129.45
  assertion result.gross_charge = $334.26

#[test]
declaration scope Oracle_AplusMurciaIp_6:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_6:
  definition result.taxable_base equals $167129.46
  assertion result.gross_charge = $334.26

#[test]
declaration scope Oracle_AplusMurciaIp_7:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_7:
  definition result.taxable_base equals $167252.90
  assertion result.gross_charge = $334.63

#[test]
declaration scope Oracle_AplusMurciaIp_8:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_8:
  definition result.taxable_base equals $334252.87
  assertion result.gross_charge = $835.63

#[test]
declaration scope Oracle_AplusMurciaIp_9:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_9:
  definition result.taxable_base equals $334252.88
  assertion result.gross_charge = $835.63

#[test]
declaration scope Oracle_AplusMurciaIp_10:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_10:
  definition result.taxable_base equals $334252.89
  assertion result.gross_charge = $835.63

#[test]
declaration scope Oracle_AplusMurciaIp_11:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_11:
  definition result.taxable_base equals $334376.33
  assertion result.gross_charge = $836.25

#[test]
declaration scope Oracle_AplusMurciaIp_12:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_12:
  definition result.taxable_base equals $668499.74
  assertion result.gross_charge = $2506.86

#[test]
declaration scope Oracle_AplusMurciaIp_13:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_13:
  definition result.taxable_base equals $668499.75
  assertion result.gross_charge = $2506.86

#[test]
declaration scope Oracle_AplusMurciaIp_14:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_14:
  definition result.taxable_base equals $668499.76
  assertion result.gross_charge = $2506.86

#[test]
declaration scope Oracle_AplusMurciaIp_15:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_15:
  definition result.taxable_base equals $668623.20
  assertion result.gross_charge = $2507.97

#[test]
declaration scope Oracle_AplusMurciaIp_16:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_16:
  definition result.taxable_base equals $1336999.50
  assertion result.gross_charge = $8523.36

#[test]
declaration scope Oracle_AplusMurciaIp_17:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_17:
  definition result.taxable_base equals $1336999.51
  assertion result.gross_charge = $8523.36

#[test]
declaration scope Oracle_AplusMurciaIp_18:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_18:
  definition result.taxable_base equals $1336999.52
  assertion result.gross_charge = $8523.36

#[test]
declaration scope Oracle_AplusMurciaIp_19:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_19:
  definition result.taxable_base equals $1337122.96
  assertion result.gross_charge = $8524.96

#[test]
declaration scope Oracle_AplusMurciaIp_20:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_20:
  definition result.taxable_base equals $2673999.00
  assertion result.gross_charge = $25904.35

#[test]
declaration scope Oracle_AplusMurciaIp_21:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_21:
  definition result.taxable_base equals $2673999.01
  assertion result.gross_charge = $25904.35

#[test]
declaration scope Oracle_AplusMurciaIp_22:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_22:
  definition result.taxable_base equals $2673999.02
  assertion result.gross_charge = $25904.35

#[test]
declaration scope Oracle_AplusMurciaIp_23:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_23:
  definition result.taxable_base equals $2674122.46
  assertion result.gross_charge = $25906.45

#[test]
declaration scope Oracle_AplusMurciaIp_24:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_24:
  definition result.taxable_base equals $5347998.02
  assertion result.gross_charge = $71362.33

#[test]
declaration scope Oracle_AplusMurciaIp_25:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_25:
  definition result.taxable_base equals $5347998.03
  assertion result.gross_charge = $71362.33

#[test]
declaration scope Oracle_AplusMurciaIp_26:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_26:
  definition result.taxable_base equals $5347998.04
  assertion result.gross_charge = $71362.33

#[test]
declaration scope Oracle_AplusMurciaIp_27:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_27:
  definition result.taxable_base equals $5348121.48
  assertion result.gross_charge = $71364.92

#[test]
declaration scope Oracle_AplusMurciaIp_28:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_28:
  definition result.taxable_base equals $10695996.05
  assertion result.gross_charge = $183670.29

#[test]
declaration scope Oracle_AplusMurciaIp_29:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_29:
  definition result.taxable_base equals $10695996.06
  assertion result.gross_charge = $183670.29

#[test]
declaration scope Oracle_AplusMurciaIp_30:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_30:
  definition result.taxable_base equals $10695996.07
  assertion result.gross_charge = $183670.29

#[test]
declaration scope Oracle_AplusMurciaIp_31:
  output result scope Aplusmurciaip.AplusMurciaIp

scope Oracle_AplusMurciaIp_31:
  definition result.taxable_base equals $10696119.51
  assertion result.gross_charge = $183674.61
```
