> Using Aplusbalearsip

# Pruebas públicas AplusBalearsIp

```catala
#[test]
declaration scope Check_AplusBalearsIp_0:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_0:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusBalearsIp_1:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_1:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusBalearsIp_2:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_2:
  definition result.taxable_base equals $100.00
  assertion result.gross_charge = $0.28

#[test]
declaration scope Check_AplusBalearsIp_3:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_3:
  definition result.taxable_base equals $170,472.03
  assertion result.gross_charge = $477.32

#[test]
declaration scope Check_AplusBalearsIp_4:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_4:
  definition result.taxable_base equals $170,472.04
  assertion result.gross_charge = $477.32

#[test]
declaration scope Check_AplusBalearsIp_5:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_5:
  definition result.taxable_base equals $170,472.05
  assertion result.gross_charge = $477.32

#[test]
declaration scope Check_AplusBalearsIp_6:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_6:
  definition result.taxable_base equals $170,572.04
  assertion result.gross_charge = $477.73

#[test]
declaration scope Check_AplusBalearsIp_7:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_7:
  definition result.taxable_base equals $340,937.03
  assertion result.gross_charge = $1,176.23

#[test]
declaration scope Check_AplusBalearsIp_8:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_8:
  definition result.taxable_base equals $340,937.04
  assertion result.gross_charge = $1,176.23

#[test]
declaration scope Check_AplusBalearsIp_9:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_9:
  definition result.taxable_base equals $340,937.05
  assertion result.gross_charge = $1,176.23

#[test]
declaration scope Check_AplusBalearsIp_10:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_10:
  definition result.taxable_base equals $341,037.04
  assertion result.gross_charge = $1,176.92

#[test]
declaration scope Check_AplusBalearsIp_11:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_11:
  definition result.taxable_base equals $681,869.74
  assertion result.gross_charge = $3,528.67

#[test]
declaration scope Check_AplusBalearsIp_12:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_12:
  definition result.taxable_base equals $681,869.75
  assertion result.gross_charge = $3,528.67

#[test]
declaration scope Check_AplusBalearsIp_13:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_13:
  definition result.taxable_base equals $681,869.76
  assertion result.gross_charge = $3,528.67

#[test]
declaration scope Check_AplusBalearsIp_14:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_14:
  definition result.taxable_base equals $681,969.75
  assertion result.gross_charge = $3,529.91

#[test]
declaration scope Check_AplusBalearsIp_15:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_15:
  definition result.taxable_base equals $1,336,739.50
  assertion result.gross_charge = $11,649.05

#[test]
declaration scope Check_AplusBalearsIp_16:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_16:
  definition result.taxable_base equals $1,336,739.51
  assertion result.gross_charge = $11,649.06

#[test]
declaration scope Check_AplusBalearsIp_17:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_17:
  definition result.taxable_base equals $1,336,739.52
  assertion result.gross_charge = $11,649.06

#[test]
declaration scope Check_AplusBalearsIp_18:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_18:
  definition result.taxable_base equals $1,336,839.51
  assertion result.gross_charge = $11,650.85

#[test]
declaration scope Check_AplusBalearsIp_19:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_19:
  definition result.taxable_base equals $2,727,478.99
  assertion result.gross_charge = $36,543.30

#[test]
declaration scope Check_AplusBalearsIp_20:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_20:
  definition result.taxable_base equals $2,727,479.00
  assertion result.gross_charge = $36,543.30

#[test]
declaration scope Check_AplusBalearsIp_21:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_21:
  definition result.taxable_base equals $2,727,479.01
  assertion result.gross_charge = $36,543.30

#[test]
declaration scope Check_AplusBalearsIp_22:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_22:
  definition result.taxable_base equals $2,727,579.00
  assertion result.gross_charge = $36,545.65

#[test]
declaration scope Check_AplusBalearsIp_23:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_23:
  definition result.taxable_base equals $5,454,957.99
  assertion result.gross_charge = $100,639.06

#[test]
declaration scope Check_AplusBalearsIp_24:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_24:
  definition result.taxable_base equals $5,454,958.00
  assertion result.gross_charge = $100,639.06

#[test]
declaration scope Check_AplusBalearsIp_25:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_25:
  definition result.taxable_base equals $5,454,958.01
  assertion result.gross_charge = $100,639.06

#[test]
declaration scope Check_AplusBalearsIp_26:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_26:
  definition result.taxable_base equals $5,455,058.00
  assertion result.gross_charge = $100,641.96

#[test]
declaration scope Check_AplusBalearsIp_27:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_27:
  definition result.taxable_base equals $10,909,915.98
  assertion result.gross_charge = $258,832.84

#[test]
declaration scope Check_AplusBalearsIp_28:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_28:
  definition result.taxable_base equals $10,909,915.99
  assertion result.gross_charge = $258,832.84

#[test]
declaration scope Check_AplusBalearsIp_29:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_29:
  definition result.taxable_base equals $10,909,916.00
  assertion result.gross_charge = $258,832.84

#[test]
declaration scope Check_AplusBalearsIp_30:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Check_AplusBalearsIp_30:
  definition result.taxable_base equals $10,910,015.99
  assertion result.gross_charge = $258,836.29
```
