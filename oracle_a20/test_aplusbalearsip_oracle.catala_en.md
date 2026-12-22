> Using Aplusbalearsip

```catala
#[test]
declaration scope Oracle_AplusBalearsIp_1:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_1:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsIp_2:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_2:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsIp_3:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_3:
  definition result.taxable_base equals $123.45
  assertion result.gross_charge = $0.35

#[test]
declaration scope Oracle_AplusBalearsIp_4:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_4:
  definition result.taxable_base equals $170472.03
  assertion result.gross_charge = $477.32

#[test]
declaration scope Oracle_AplusBalearsIp_5:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_5:
  definition result.taxable_base equals $170472.04
  assertion result.gross_charge = $477.32

#[test]
declaration scope Oracle_AplusBalearsIp_6:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_6:
  definition result.taxable_base equals $170472.05
  assertion result.gross_charge = $477.32

#[test]
declaration scope Oracle_AplusBalearsIp_7:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_7:
  definition result.taxable_base equals $170595.49
  assertion result.gross_charge = $477.83

#[test]
declaration scope Oracle_AplusBalearsIp_8:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_8:
  definition result.taxable_base equals $340937.03
  assertion result.gross_charge = $1176.23

#[test]
declaration scope Oracle_AplusBalearsIp_9:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_9:
  definition result.taxable_base equals $340937.04
  assertion result.gross_charge = $1176.23

#[test]
declaration scope Oracle_AplusBalearsIp_10:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_10:
  definition result.taxable_base equals $340937.05
  assertion result.gross_charge = $1176.23

#[test]
declaration scope Oracle_AplusBalearsIp_11:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_11:
  definition result.taxable_base equals $341060.49
  assertion result.gross_charge = $1177.08

#[test]
declaration scope Oracle_AplusBalearsIp_12:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_12:
  definition result.taxable_base equals $681869.74
  assertion result.gross_charge = $3528.67

#[test]
declaration scope Oracle_AplusBalearsIp_13:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_13:
  definition result.taxable_base equals $681869.75
  assertion result.gross_charge = $3528.67

#[test]
declaration scope Oracle_AplusBalearsIp_14:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_14:
  definition result.taxable_base equals $681869.76
  assertion result.gross_charge = $3528.67

#[test]
declaration scope Oracle_AplusBalearsIp_15:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_15:
  definition result.taxable_base equals $681993.20
  assertion result.gross_charge = $3530.20

#[test]
declaration scope Oracle_AplusBalearsIp_16:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_16:
  definition result.taxable_base equals $1336739.50
  assertion result.gross_charge = $11649.05

#[test]
declaration scope Oracle_AplusBalearsIp_17:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_17:
  definition result.taxable_base equals $1336739.51
  assertion result.gross_charge = $11649.06

#[test]
declaration scope Oracle_AplusBalearsIp_18:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_18:
  definition result.taxable_base equals $1336739.52
  assertion result.gross_charge = $11649.06

#[test]
declaration scope Oracle_AplusBalearsIp_19:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_19:
  definition result.taxable_base equals $1336862.96
  assertion result.gross_charge = $11651.27

#[test]
declaration scope Oracle_AplusBalearsIp_20:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_20:
  definition result.taxable_base equals $2727478.99
  assertion result.gross_charge = $36543.30

#[test]
declaration scope Oracle_AplusBalearsIp_21:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_21:
  definition result.taxable_base equals $2727479.00
  assertion result.gross_charge = $36543.30

#[test]
declaration scope Oracle_AplusBalearsIp_22:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_22:
  definition result.taxable_base equals $2727479.01
  assertion result.gross_charge = $36543.30

#[test]
declaration scope Oracle_AplusBalearsIp_23:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_23:
  definition result.taxable_base equals $2727602.45
  assertion result.gross_charge = $36546.20

#[test]
declaration scope Oracle_AplusBalearsIp_24:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_24:
  definition result.taxable_base equals $5454957.99
  assertion result.gross_charge = $100639.06

#[test]
declaration scope Oracle_AplusBalearsIp_25:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_25:
  definition result.taxable_base equals $5454958.00
  assertion result.gross_charge = $100639.06

#[test]
declaration scope Oracle_AplusBalearsIp_26:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_26:
  definition result.taxable_base equals $5454958.01
  assertion result.gross_charge = $100639.06

#[test]
declaration scope Oracle_AplusBalearsIp_27:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_27:
  definition result.taxable_base equals $5455081.45
  assertion result.gross_charge = $100642.64

#[test]
declaration scope Oracle_AplusBalearsIp_28:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_28:
  definition result.taxable_base equals $10909915.98
  assertion result.gross_charge = $258832.84

#[test]
declaration scope Oracle_AplusBalearsIp_29:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_29:
  definition result.taxable_base equals $10909915.99
  assertion result.gross_charge = $258832.84

#[test]
declaration scope Oracle_AplusBalearsIp_30:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_30:
  definition result.taxable_base equals $10909916.00
  assertion result.gross_charge = $258832.84

#[test]
declaration scope Oracle_AplusBalearsIp_31:
  output result scope Aplusbalearsip.AplusBalearsIp

scope Oracle_AplusBalearsIp_31:
  definition result.taxable_base equals $10910039.44
  assertion result.gross_charge = $258837.10
```
