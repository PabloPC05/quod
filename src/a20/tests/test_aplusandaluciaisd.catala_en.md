> Using Aplusandaluciaisd

# Pruebas públicas AplusAndaluciaIsd

```catala
#[test]
declaration scope Check_AplusAndaluciaIsd_0:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_0:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusAndaluciaIsd_1:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_1:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusAndaluciaIsd_2:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_2:
  definition result.taxable_base equals $100.00
  assertion result.gross_charge = $7.00

#[test]
declaration scope Check_AplusAndaluciaIsd_3:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_3:
  definition result.taxable_base equals $7,999.99
  assertion result.gross_charge = $560.00

#[test]
declaration scope Check_AplusAndaluciaIsd_4:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_4:
  definition result.taxable_base equals $8,000.00
  assertion result.gross_charge = $560.00

#[test]
declaration scope Check_AplusAndaluciaIsd_5:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_5:
  definition result.taxable_base equals $8,000.01
  assertion result.gross_charge = $560.00

#[test]
declaration scope Check_AplusAndaluciaIsd_6:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_6:
  definition result.taxable_base equals $8,100.00
  assertion result.gross_charge = $568.00

#[test]
declaration scope Check_AplusAndaluciaIsd_7:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_7:
  definition result.taxable_base equals $14,999.99
  assertion result.gross_charge = $1,120.00

#[test]
declaration scope Check_AplusAndaluciaIsd_8:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_8:
  definition result.taxable_base equals $15,000.00
  assertion result.gross_charge = $1,120.00

#[test]
declaration scope Check_AplusAndaluciaIsd_9:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_9:
  definition result.taxable_base equals $15,000.01
  assertion result.gross_charge = $1,120.00

#[test]
declaration scope Check_AplusAndaluciaIsd_10:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_10:
  definition result.taxable_base equals $15,100.00
  assertion result.gross_charge = $1,130.00

#[test]
declaration scope Check_AplusAndaluciaIsd_11:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_11:
  definition result.taxable_base equals $29,999.99
  assertion result.gross_charge = $2,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_12:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_12:
  definition result.taxable_base equals $30,000.00
  assertion result.gross_charge = $2,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_13:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_13:
  definition result.taxable_base equals $30,000.01
  assertion result.gross_charge = $2,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_14:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_14:
  definition result.taxable_base equals $30,100.00
  assertion result.gross_charge = $2,632.00

#[test]
declaration scope Check_AplusAndaluciaIsd_15:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_15:
  definition result.taxable_base equals $49,999.99
  assertion result.gross_charge = $5,020.00

#[test]
declaration scope Check_AplusAndaluciaIsd_16:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_16:
  definition result.taxable_base equals $50,000.00
  assertion result.gross_charge = $5,020.00

#[test]
declaration scope Check_AplusAndaluciaIsd_17:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_17:
  definition result.taxable_base equals $50,000.01
  assertion result.gross_charge = $5,020.00

#[test]
declaration scope Check_AplusAndaluciaIsd_18:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_18:
  definition result.taxable_base equals $50,100.00
  assertion result.gross_charge = $5,034.00

#[test]
declaration scope Check_AplusAndaluciaIsd_19:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_19:
  definition result.taxable_base equals $69,999.99
  assertion result.gross_charge = $7,820.00

#[test]
declaration scope Check_AplusAndaluciaIsd_20:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_20:
  definition result.taxable_base equals $70,000.00
  assertion result.gross_charge = $7,820.00

#[test]
declaration scope Check_AplusAndaluciaIsd_21:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_21:
  definition result.taxable_base equals $70,000.01
  assertion result.gross_charge = $7,820.00

#[test]
declaration scope Check_AplusAndaluciaIsd_22:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_22:
  definition result.taxable_base equals $70,100.00
  assertion result.gross_charge = $7,836.00

#[test]
declaration scope Check_AplusAndaluciaIsd_23:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_23:
  definition result.taxable_base equals $99,999.99
  assertion result.gross_charge = $12,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_24:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_24:
  definition result.taxable_base equals $100,000.00
  assertion result.gross_charge = $12,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_25:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_25:
  definition result.taxable_base equals $100,000.01
  assertion result.gross_charge = $12,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_26:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_26:
  definition result.taxable_base equals $100,100.00
  assertion result.gross_charge = $12,638.00

#[test]
declaration scope Check_AplusAndaluciaIsd_27:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_27:
  definition result.taxable_base equals $149,999.99
  assertion result.gross_charge = $21,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_28:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_28:
  definition result.taxable_base equals $150,000.00
  assertion result.gross_charge = $21,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_29:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_29:
  definition result.taxable_base equals $150,000.01
  assertion result.gross_charge = $21,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_30:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_30:
  definition result.taxable_base equals $150,100.00
  assertion result.gross_charge = $21,640.00

#[test]
declaration scope Check_AplusAndaluciaIsd_31:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_31:
  definition result.taxable_base equals $199,999.99
  assertion result.gross_charge = $31,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_32:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_32:
  definition result.taxable_base equals $200,000.00
  assertion result.gross_charge = $31,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_33:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_33:
  definition result.taxable_base equals $200,000.01
  assertion result.gross_charge = $31,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_34:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_34:
  definition result.taxable_base equals $200,100.00
  assertion result.gross_charge = $31,642.00

#[test]
declaration scope Check_AplusAndaluciaIsd_35:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_35:
  definition result.taxable_base equals $399,999.99
  assertion result.gross_charge = $75,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_36:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_36:
  definition result.taxable_base equals $400,000.00
  assertion result.gross_charge = $75,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_37:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_37:
  definition result.taxable_base equals $400,000.01
  assertion result.gross_charge = $75,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_38:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_38:
  definition result.taxable_base equals $400,100.00
  assertion result.gross_charge = $75,644.00

#[test]
declaration scope Check_AplusAndaluciaIsd_39:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_39:
  definition result.taxable_base equals $799,999.99
  assertion result.gross_charge = $171,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_40:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_40:
  definition result.taxable_base equals $800,000.00
  assertion result.gross_charge = $171,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_41:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_41:
  definition result.taxable_base equals $800,000.01
  assertion result.gross_charge = $171,620.00

#[test]
declaration scope Check_AplusAndaluciaIsd_42:
  output result scope Aplusandaluciaisd.AplusAndaluciaIsd

scope Check_AplusAndaluciaIsd_42:
  definition result.taxable_base equals $800,100.00
  assertion result.gross_charge = $171,646.00
```
