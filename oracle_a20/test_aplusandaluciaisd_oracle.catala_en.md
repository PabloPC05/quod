> Using Aplusandaluciaisd

```catala
#[test]
declaration scope Oracle_AplusAndaluciaIsd_1:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_1:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_2:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_2:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_3:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_3:
  definition result.taxable_base equals $123.45
  assertion result.gross_charge = $8.64

#[test]
declaration scope Oracle_AplusAndaluciaIsd_4:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_4:
  definition result.taxable_base equals $7999.99
  assertion result.gross_charge = $560.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_5:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_5:
  definition result.taxable_base equals $8000.00
  assertion result.gross_charge = $560.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_6:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_6:
  definition result.taxable_base equals $8000.01
  assertion result.gross_charge = $560.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_7:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_7:
  definition result.taxable_base equals $8123.45
  assertion result.gross_charge = $569.88

#[test]
declaration scope Oracle_AplusAndaluciaIsd_8:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_8:
  definition result.taxable_base equals $14999.99
  assertion result.gross_charge = $1120.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_9:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_9:
  definition result.taxable_base equals $15000.00
  assertion result.gross_charge = $1120.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_10:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_10:
  definition result.taxable_base equals $15000.01
  assertion result.gross_charge = $1120.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_11:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_11:
  definition result.taxable_base equals $15123.45
  assertion result.gross_charge = $1132.35

#[test]
declaration scope Oracle_AplusAndaluciaIsd_12:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_12:
  definition result.taxable_base equals $29999.99
  assertion result.gross_charge = $2620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_13:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_13:
  definition result.taxable_base equals $30000.00
  assertion result.gross_charge = $2620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_14:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_14:
  definition result.taxable_base equals $30000.01
  assertion result.gross_charge = $2620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_15:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_15:
  definition result.taxable_base equals $30123.45
  assertion result.gross_charge = $2634.81

#[test]
declaration scope Oracle_AplusAndaluciaIsd_16:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_16:
  definition result.taxable_base equals $49999.99
  assertion result.gross_charge = $5020.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_17:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_17:
  definition result.taxable_base equals $50000.00
  assertion result.gross_charge = $5020.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_18:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_18:
  definition result.taxable_base equals $50000.01
  assertion result.gross_charge = $5020.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_19:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_19:
  definition result.taxable_base equals $50123.45
  assertion result.gross_charge = $5037.28

#[test]
declaration scope Oracle_AplusAndaluciaIsd_20:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_20:
  definition result.taxable_base equals $69999.99
  assertion result.gross_charge = $7820.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_21:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_21:
  definition result.taxable_base equals $70000.00
  assertion result.gross_charge = $7820.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_22:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_22:
  definition result.taxable_base equals $70000.01
  assertion result.gross_charge = $7820.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_23:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_23:
  definition result.taxable_base equals $70123.45
  assertion result.gross_charge = $7839.75

#[test]
declaration scope Oracle_AplusAndaluciaIsd_24:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_24:
  definition result.taxable_base equals $99999.99
  assertion result.gross_charge = $12620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_25:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_25:
  definition result.taxable_base equals $100000.00
  assertion result.gross_charge = $12620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_26:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_26:
  definition result.taxable_base equals $100000.01
  assertion result.gross_charge = $12620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_27:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_27:
  definition result.taxable_base equals $100123.45
  assertion result.gross_charge = $12642.22

#[test]
declaration scope Oracle_AplusAndaluciaIsd_28:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_28:
  definition result.taxable_base equals $149999.99
  assertion result.gross_charge = $21620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_29:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_29:
  definition result.taxable_base equals $150000.00
  assertion result.gross_charge = $21620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_30:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_30:
  definition result.taxable_base equals $150000.01
  assertion result.gross_charge = $21620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_31:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_31:
  definition result.taxable_base equals $150123.45
  assertion result.gross_charge = $21644.69

#[test]
declaration scope Oracle_AplusAndaluciaIsd_32:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_32:
  definition result.taxable_base equals $199999.99
  assertion result.gross_charge = $31620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_33:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_33:
  definition result.taxable_base equals $200000.00
  assertion result.gross_charge = $31620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_34:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_34:
  definition result.taxable_base equals $200000.01
  assertion result.gross_charge = $31620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_35:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_35:
  definition result.taxable_base equals $200123.45
  assertion result.gross_charge = $31647.16

#[test]
declaration scope Oracle_AplusAndaluciaIsd_36:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_36:
  definition result.taxable_base equals $399999.99
  assertion result.gross_charge = $75620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_37:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_37:
  definition result.taxable_base equals $400000.00
  assertion result.gross_charge = $75620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_38:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_38:
  definition result.taxable_base equals $400000.01
  assertion result.gross_charge = $75620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_39:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_39:
  definition result.taxable_base equals $400123.45
  assertion result.gross_charge = $75649.63

#[test]
declaration scope Oracle_AplusAndaluciaIsd_40:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_40:
  definition result.taxable_base equals $799999.99
  assertion result.gross_charge = $171620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_41:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_41:
  definition result.taxable_base equals $800000.00
  assertion result.gross_charge = $171620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_42:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_42:
  definition result.taxable_base equals $800000.01
  assertion result.gross_charge = $171620.00

#[test]
declaration scope Oracle_AplusAndaluciaIsd_43:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Oracle_AplusAndaluciaIsd_43:
  definition result.taxable_base equals $800123.45
  assertion result.gross_charge = $171652.10
```
