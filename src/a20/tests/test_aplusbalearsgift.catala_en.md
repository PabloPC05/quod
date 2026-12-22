> Using Aplusbalearsgift

# Pruebas públicas AplusBalearsGift

```catala
#[test]
declaration scope Check_AplusBalearsGift_0:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_0:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusBalearsGift_1:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_1:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusBalearsGift_2:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_2:
  definition result.taxable_base equals $100.00
  assertion result.gross_charge = $7.65

#[test]
declaration scope Check_AplusBalearsGift_3:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_3:
  definition result.taxable_base equals $7,999.99
  assertion result.gross_charge = $612.00

#[test]
declaration scope Check_AplusBalearsGift_4:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_4:
  definition result.taxable_base equals $8,000.00
  assertion result.gross_charge = $612.00

#[test]
declaration scope Check_AplusBalearsGift_5:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_5:
  definition result.taxable_base equals $8,000.01
  assertion result.gross_charge = $612.00

#[test]
declaration scope Check_AplusBalearsGift_6:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_6:
  definition result.taxable_base equals $8,100.00
  assertion result.gross_charge = $620.50

#[test]
declaration scope Check_AplusBalearsGift_7:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_7:
  definition result.taxable_base equals $15,999.99
  assertion result.gross_charge = $1,292.00

#[test]
declaration scope Check_AplusBalearsGift_8:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_8:
  definition result.taxable_base equals $16,000.00
  assertion result.gross_charge = $1,292.00

#[test]
declaration scope Check_AplusBalearsGift_9:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_9:
  definition result.taxable_base equals $16,000.01
  assertion result.gross_charge = $1,292.00

#[test]
declaration scope Check_AplusBalearsGift_10:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_10:
  definition result.taxable_base equals $16,100.00
  assertion result.gross_charge = $1,301.35

#[test]
declaration scope Check_AplusBalearsGift_11:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_11:
  definition result.taxable_base equals $23,999.99
  assertion result.gross_charge = $2,040.00

#[test]
declaration scope Check_AplusBalearsGift_12:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_12:
  definition result.taxable_base equals $24,000.00
  assertion result.gross_charge = $2,040.00

#[test]
declaration scope Check_AplusBalearsGift_13:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_13:
  definition result.taxable_base equals $24,000.01
  assertion result.gross_charge = $2,040.00

#[test]
declaration scope Check_AplusBalearsGift_14:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_14:
  definition result.taxable_base equals $24,100.00
  assertion result.gross_charge = $2,050.20

#[test]
declaration scope Check_AplusBalearsGift_15:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_15:
  definition result.taxable_base equals $31,999.99
  assertion result.gross_charge = $2,856.00

#[test]
declaration scope Check_AplusBalearsGift_16:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_16:
  definition result.taxable_base equals $32,000.00
  assertion result.gross_charge = $2,856.00

#[test]
declaration scope Check_AplusBalearsGift_17:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_17:
  definition result.taxable_base equals $32,000.01
  assertion result.gross_charge = $2,856.00

#[test]
declaration scope Check_AplusBalearsGift_18:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_18:
  definition result.taxable_base equals $32,100.00
  assertion result.gross_charge = $2,867.05

#[test]
declaration scope Check_AplusBalearsGift_19:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_19:
  definition result.taxable_base equals $39,999.99
  assertion result.gross_charge = $3,740.00

#[test]
declaration scope Check_AplusBalearsGift_20:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_20:
  definition result.taxable_base equals $40,000.00
  assertion result.gross_charge = $3,740.00

#[test]
declaration scope Check_AplusBalearsGift_21:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_21:
  definition result.taxable_base equals $40,000.01
  assertion result.gross_charge = $3,740.00

#[test]
declaration scope Check_AplusBalearsGift_22:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_22:
  definition result.taxable_base equals $40,100.00
  assertion result.gross_charge = $3,751.90

#[test]
declaration scope Check_AplusBalearsGift_23:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_23:
  definition result.taxable_base equals $47,999.99
  assertion result.gross_charge = $4,692.00

#[test]
declaration scope Check_AplusBalearsGift_24:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_24:
  definition result.taxable_base equals $48,000.00
  assertion result.gross_charge = $4,692.00

#[test]
declaration scope Check_AplusBalearsGift_25:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_25:
  definition result.taxable_base equals $48,000.01
  assertion result.gross_charge = $4,692.00

#[test]
declaration scope Check_AplusBalearsGift_26:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_26:
  definition result.taxable_base equals $48,100.00
  assertion result.gross_charge = $4,704.75

#[test]
declaration scope Check_AplusBalearsGift_27:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_27:
  definition result.taxable_base equals $55,999.99
  assertion result.gross_charge = $5,712.00

#[test]
declaration scope Check_AplusBalearsGift_28:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_28:
  definition result.taxable_base equals $56,000.00
  assertion result.gross_charge = $5,712.00

#[test]
declaration scope Check_AplusBalearsGift_29:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_29:
  definition result.taxable_base equals $56,000.01
  assertion result.gross_charge = $5,712.00

#[test]
declaration scope Check_AplusBalearsGift_30:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_30:
  definition result.taxable_base equals $56,100.00
  assertion result.gross_charge = $5,725.60

#[test]
declaration scope Check_AplusBalearsGift_31:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_31:
  definition result.taxable_base equals $63,999.99
  assertion result.gross_charge = $6,800.00

#[test]
declaration scope Check_AplusBalearsGift_32:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_32:
  definition result.taxable_base equals $64,000.00
  assertion result.gross_charge = $6,800.00

#[test]
declaration scope Check_AplusBalearsGift_33:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_33:
  definition result.taxable_base equals $64,000.01
  assertion result.gross_charge = $6,800.00

#[test]
declaration scope Check_AplusBalearsGift_34:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_34:
  definition result.taxable_base equals $64,100.00
  assertion result.gross_charge = $6,814.45

#[test]
declaration scope Check_AplusBalearsGift_35:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_35:
  definition result.taxable_base equals $71,999.99
  assertion result.gross_charge = $7,956.00

#[test]
declaration scope Check_AplusBalearsGift_36:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_36:
  definition result.taxable_base equals $72,000.00
  assertion result.gross_charge = $7,956.00

#[test]
declaration scope Check_AplusBalearsGift_37:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_37:
  definition result.taxable_base equals $72,000.01
  assertion result.gross_charge = $7,956.00

#[test]
declaration scope Check_AplusBalearsGift_38:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_38:
  definition result.taxable_base equals $72,100.00
  assertion result.gross_charge = $7,971.30

#[test]
declaration scope Check_AplusBalearsGift_39:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_39:
  definition result.taxable_base equals $79,999.99
  assertion result.gross_charge = $9,180.00

#[test]
declaration scope Check_AplusBalearsGift_40:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_40:
  definition result.taxable_base equals $80,000.00
  assertion result.gross_charge = $9,180.00

#[test]
declaration scope Check_AplusBalearsGift_41:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_41:
  definition result.taxable_base equals $80,000.01
  assertion result.gross_charge = $9,180.00

#[test]
declaration scope Check_AplusBalearsGift_42:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_42:
  definition result.taxable_base equals $80,100.00
  assertion result.gross_charge = $9,196.15

#[test]
declaration scope Check_AplusBalearsGift_43:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_43:
  definition result.taxable_base equals $119,999.99
  assertion result.gross_charge = $15,640.00

#[test]
declaration scope Check_AplusBalearsGift_44:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_44:
  definition result.taxable_base equals $120,000.00
  assertion result.gross_charge = $15,640.00

#[test]
declaration scope Check_AplusBalearsGift_45:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_45:
  definition result.taxable_base equals $120,000.01
  assertion result.gross_charge = $15,640.00

#[test]
declaration scope Check_AplusBalearsGift_46:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_46:
  definition result.taxable_base equals $120,100.00
  assertion result.gross_charge = $15,658.70

#[test]
declaration scope Check_AplusBalearsGift_47:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_47:
  definition result.taxable_base equals $159,999.99
  assertion result.gross_charge = $23,120.00

#[test]
declaration scope Check_AplusBalearsGift_48:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_48:
  definition result.taxable_base equals $160,000.00
  assertion result.gross_charge = $23,120.00

#[test]
declaration scope Check_AplusBalearsGift_49:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_49:
  definition result.taxable_base equals $160,000.01
  assertion result.gross_charge = $23,120.00

#[test]
declaration scope Check_AplusBalearsGift_50:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_50:
  definition result.taxable_base equals $160,100.00
  assertion result.gross_charge = $23,141.25

#[test]
declaration scope Check_AplusBalearsGift_51:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_51:
  definition result.taxable_base equals $239,999.99
  assertion result.gross_charge = $40,120.00

#[test]
declaration scope Check_AplusBalearsGift_52:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_52:
  definition result.taxable_base equals $240,000.00
  assertion result.gross_charge = $40,120.00

#[test]
declaration scope Check_AplusBalearsGift_53:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_53:
  definition result.taxable_base equals $240,000.01
  assertion result.gross_charge = $40,120.00

#[test]
declaration scope Check_AplusBalearsGift_54:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_54:
  definition result.taxable_base equals $240,100.00
  assertion result.gross_charge = $40,145.50

#[test]
declaration scope Check_AplusBalearsGift_55:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_55:
  definition result.taxable_base equals $399,999.99
  assertion result.gross_charge = $80,920.00

#[test]
declaration scope Check_AplusBalearsGift_56:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_56:
  definition result.taxable_base equals $400,000.00
  assertion result.gross_charge = $80,920.00

#[test]
declaration scope Check_AplusBalearsGift_57:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_57:
  definition result.taxable_base equals $400,000.01
  assertion result.gross_charge = $80,920.00

#[test]
declaration scope Check_AplusBalearsGift_58:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_58:
  definition result.taxable_base equals $400,100.00
  assertion result.gross_charge = $80,949.75

#[test]
declaration scope Check_AplusBalearsGift_59:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_59:
  definition result.taxable_base equals $799,999.99
  assertion result.gross_charge = $199,920.00

#[test]
declaration scope Check_AplusBalearsGift_60:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_60:
  definition result.taxable_base equals $800,000.00
  assertion result.gross_charge = $199,920.00

#[test]
declaration scope Check_AplusBalearsGift_61:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_61:
  definition result.taxable_base equals $800,000.01
  assertion result.gross_charge = $199,920.00

#[test]
declaration scope Check_AplusBalearsGift_62:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Check_AplusBalearsGift_62:
  definition result.taxable_base equals $800,100.00
  assertion result.gross_charge = $199,954.00
```
