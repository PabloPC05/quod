> Using Aplusvalenciaisd

```catala
#[test]
declaration scope Oracle_AplusValenciaIsd_1:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_1:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusValenciaIsd_2:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_2:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusValenciaIsd_3:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_3:
  definition result.taxable_base equals $123.45
  assertion result.gross_charge = $9.44

#[test]
declaration scope Oracle_AplusValenciaIsd_4:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_4:
  definition result.taxable_base equals $7993.45
  assertion result.gross_charge = $611.50

#[test]
declaration scope Oracle_AplusValenciaIsd_5:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_5:
  definition result.taxable_base equals $7993.46
  assertion result.gross_charge = $611.50

#[test]
declaration scope Oracle_AplusValenciaIsd_6:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_6:
  definition result.taxable_base equals $7993.47
  assertion result.gross_charge = $611.50

#[test]
declaration scope Oracle_AplusValenciaIsd_7:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_7:
  definition result.taxable_base equals $8116.91
  assertion result.gross_charge = $621.99

#[test]
declaration scope Oracle_AplusValenciaIsd_8:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_8:
  definition result.taxable_base equals $15662.37
  assertion result.gross_charge = $1263.36

#[test]
declaration scope Oracle_AplusValenciaIsd_9:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_9:
  definition result.taxable_base equals $15662.38
  assertion result.gross_charge = $1263.36

#[test]
declaration scope Oracle_AplusValenciaIsd_10:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_10:
  definition result.taxable_base equals $15662.39
  assertion result.gross_charge = $1263.36

#[test]
declaration scope Oracle_AplusValenciaIsd_11:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_11:
  definition result.taxable_base equals $15785.83
  assertion result.gross_charge = $1274.90

#[test]
declaration scope Oracle_AplusValenciaIsd_12:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_12:
  definition result.taxable_base equals $23493.55
  assertion result.gross_charge = $1995.57

#[test]
declaration scope Oracle_AplusValenciaIsd_13:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_13:
  definition result.taxable_base equals $23493.56
  assertion result.gross_charge = $1995.58

#[test]
declaration scope Oracle_AplusValenciaIsd_14:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_14:
  definition result.taxable_base equals $23493.57
  assertion result.gross_charge = $1995.58

#[test]
declaration scope Oracle_AplusValenciaIsd_15:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_15:
  definition result.taxable_base equals $23617.01
  assertion result.gross_charge = $2008.17

#[test]
declaration scope Oracle_AplusValenciaIsd_16:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_16:
  definition result.taxable_base equals $31324.74
  assertion result.gross_charge = $2794.36

#[test]
declaration scope Oracle_AplusValenciaIsd_17:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_17:
  definition result.taxable_base equals $31324.75
  assertion result.gross_charge = $2794.36

#[test]
declaration scope Oracle_AplusValenciaIsd_18:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_18:
  definition result.taxable_base equals $31324.76
  assertion result.gross_charge = $2794.36

#[test]
declaration scope Oracle_AplusValenciaIsd_19:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_19:
  definition result.taxable_base equals $31448.20
  assertion result.gross_charge = $2808.00

#[test]
declaration scope Oracle_AplusValenciaIsd_20:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_20:
  definition result.taxable_base equals $39155.93
  assertion result.gross_charge = $3659.71

#[test]
declaration scope Oracle_AplusValenciaIsd_21:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_21:
  definition result.taxable_base equals $39155.94
  assertion result.gross_charge = $3659.70

#[test]
declaration scope Oracle_AplusValenciaIsd_22:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_22:
  definition result.taxable_base equals $39155.95
  assertion result.gross_charge = $3659.70

#[test]
declaration scope Oracle_AplusValenciaIsd_23:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_23:
  definition result.taxable_base equals $39279.39
  assertion result.gross_charge = $3674.39

#[test]
declaration scope Oracle_AplusValenciaIsd_24:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_24:
  definition result.taxable_base equals $46987.12
  assertion result.gross_charge = $4591.61

#[test]
declaration scope Oracle_AplusValenciaIsd_25:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_25:
  definition result.taxable_base equals $46987.13
  assertion result.gross_charge = $4591.61

#[test]
declaration scope Oracle_AplusValenciaIsd_26:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_26:
  definition result.taxable_base equals $46987.14
  assertion result.gross_charge = $4591.61

#[test]
declaration scope Oracle_AplusValenciaIsd_27:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_27:
  definition result.taxable_base equals $47110.58
  assertion result.gross_charge = $4607.35

#[test]
declaration scope Oracle_AplusValenciaIsd_28:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_28:
  definition result.taxable_base equals $54818.30
  assertion result.gross_charge = $5590.08

#[test]
declaration scope Oracle_AplusValenciaIsd_29:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_29:
  definition result.taxable_base equals $54818.31
  assertion result.gross_charge = $5590.09

#[test]
declaration scope Oracle_AplusValenciaIsd_30:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_30:
  definition result.taxable_base equals $54818.32
  assertion result.gross_charge = $5590.09

#[test]
declaration scope Oracle_AplusValenciaIsd_31:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_31:
  definition result.taxable_base equals $54941.76
  assertion result.gross_charge = $5606.88

#[test]
declaration scope Oracle_AplusValenciaIsd_32:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_32:
  definition result.taxable_base equals $62649.49
  assertion result.gross_charge = $6655.13

#[test]
declaration scope Oracle_AplusValenciaIsd_33:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_33:
  definition result.taxable_base equals $62649.50
  assertion result.gross_charge = $6655.13

#[test]
declaration scope Oracle_AplusValenciaIsd_34:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_34:
  definition result.taxable_base equals $62649.51
  assertion result.gross_charge = $6655.13

#[test]
declaration scope Oracle_AplusValenciaIsd_35:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_35:
  definition result.taxable_base equals $62772.95
  assertion result.gross_charge = $6672.97

#[test]
declaration scope Oracle_AplusValenciaIsd_36:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_36:
  definition result.taxable_base equals $70480.68
  assertion result.gross_charge = $7786.74

#[test]
declaration scope Oracle_AplusValenciaIsd_37:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_37:
  definition result.taxable_base equals $70480.69
  assertion result.gross_charge = $7786.74

#[test]
declaration scope Oracle_AplusValenciaIsd_38:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_38:
  definition result.taxable_base equals $70480.70
  assertion result.gross_charge = $7786.74

#[test]
declaration scope Oracle_AplusValenciaIsd_39:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_39:
  definition result.taxable_base equals $70604.14
  assertion result.gross_charge = $7805.63

#[test]
declaration scope Oracle_AplusValenciaIsd_40:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_40:
  definition result.taxable_base equals $78311.87
  assertion result.gross_charge = $8984.91

#[test]
declaration scope Oracle_AplusValenciaIsd_41:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_41:
  definition result.taxable_base equals $78311.88
  assertion result.gross_charge = $8984.91

#[test]
declaration scope Oracle_AplusValenciaIsd_42:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_42:
  definition result.taxable_base equals $78311.89
  assertion result.gross_charge = $8984.91

#[test]
declaration scope Oracle_AplusValenciaIsd_43:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_43:
  definition result.taxable_base equals $78435.33
  assertion result.gross_charge = $9004.85

#[test]
declaration scope Oracle_AplusValenciaIsd_44:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_44:
  definition result.taxable_base equals $117407.70
  assertion result.gross_charge = $15298.88

#[test]
declaration scope Oracle_AplusValenciaIsd_45:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_45:
  definition result.taxable_base equals $117407.71
  assertion result.gross_charge = $15298.89

#[test]
declaration scope Oracle_AplusValenciaIsd_46:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_46:
  definition result.taxable_base equals $117407.72
  assertion result.gross_charge = $15298.89

#[test]
declaration scope Oracle_AplusValenciaIsd_47:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_47:
  definition result.taxable_base equals $117531.16
  assertion result.gross_charge = $15321.98

#[test]
declaration scope Oracle_AplusValenciaIsd_48:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_48:
  definition result.taxable_base equals $156503.54
  assertion result.gross_charge = $22609.81

#[test]
declaration scope Oracle_AplusValenciaIsd_49:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_49:
  definition result.taxable_base equals $156503.55
  assertion result.gross_charge = $22609.81

#[test]
declaration scope Oracle_AplusValenciaIsd_50:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_50:
  definition result.taxable_base equals $156503.56
  assertion result.gross_charge = $22609.81

#[test]
declaration scope Oracle_AplusValenciaIsd_51:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_51:
  definition result.taxable_base equals $156627.00
  assertion result.gross_charge = $22636.04

#[test]
declaration scope Oracle_AplusValenciaIsd_52:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_52:
  definition result.taxable_base equals $234695.22
  assertion result.gross_charge = $39225.54

#[test]
declaration scope Oracle_AplusValenciaIsd_53:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_53:
  definition result.taxable_base equals $234695.23
  assertion result.gross_charge = $39225.54

#[test]
declaration scope Oracle_AplusValenciaIsd_54:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_54:
  definition result.taxable_base equals $234695.24
  assertion result.gross_charge = $39225.54

#[test]
declaration scope Oracle_AplusValenciaIsd_55:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_55:
  definition result.taxable_base equals $234818.68
  assertion result.gross_charge = $39257.02

#[test]
declaration scope Oracle_AplusValenciaIsd_56:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_56:
  definition result.taxable_base equals $390958.36
  assertion result.gross_charge = $79072.64

#[test]
declaration scope Oracle_AplusValenciaIsd_57:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_57:
  definition result.taxable_base equals $390958.37
  assertion result.gross_charge = $79072.64

#[test]
declaration scope Oracle_AplusValenciaIsd_58:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_58:
  definition result.taxable_base equals $390958.38
  assertion result.gross_charge = $79072.64

#[test]
declaration scope Oracle_AplusValenciaIsd_59:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_59:
  definition result.taxable_base equals $391081.82
  assertion result.gross_charge = $79109.37

#[test]
declaration scope Oracle_AplusValenciaIsd_60:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_60:
  definition result.taxable_base equals $781916.74
  assertion result.gross_charge = $195382.76

#[test]
declaration scope Oracle_AplusValenciaIsd_61:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_61:
  definition result.taxable_base equals $781916.75
  assertion result.gross_charge = $195382.76

#[test]
declaration scope Oracle_AplusValenciaIsd_62:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_62:
  definition result.taxable_base equals $781916.76
  assertion result.gross_charge = $195382.76

#[test]
declaration scope Oracle_AplusValenciaIsd_63:
  output result scope Aplusvalenciaisd.AplusValenciaIsd

scope Oracle_AplusValenciaIsd_63:
  definition result.taxable_base equals $782040.20
  assertion result.gross_charge = $195424.73
```
