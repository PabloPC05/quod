> Using Aplusbalearsgift

```catala
#[test]
declaration scope Oracle_AplusBalearsGift_1:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_1:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsGift_2:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_2:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsGift_3:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_3:
  definition result.taxable_base equals $123.45
  assertion result.gross_charge = $9.44

#[test]
declaration scope Oracle_AplusBalearsGift_4:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_4:
  definition result.taxable_base equals $7999.99
  assertion result.gross_charge = $612.00

#[test]
declaration scope Oracle_AplusBalearsGift_5:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_5:
  definition result.taxable_base equals $8000.00
  assertion result.gross_charge = $612.00

#[test]
declaration scope Oracle_AplusBalearsGift_6:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_6:
  definition result.taxable_base equals $8000.01
  assertion result.gross_charge = $612.00

#[test]
declaration scope Oracle_AplusBalearsGift_7:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_7:
  definition result.taxable_base equals $8123.45
  assertion result.gross_charge = $622.49

#[test]
declaration scope Oracle_AplusBalearsGift_8:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_8:
  definition result.taxable_base equals $15999.99
  assertion result.gross_charge = $1292.00

#[test]
declaration scope Oracle_AplusBalearsGift_9:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_9:
  definition result.taxable_base equals $16000.00
  assertion result.gross_charge = $1292.00

#[test]
declaration scope Oracle_AplusBalearsGift_10:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_10:
  definition result.taxable_base equals $16000.01
  assertion result.gross_charge = $1292.00

#[test]
declaration scope Oracle_AplusBalearsGift_11:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_11:
  definition result.taxable_base equals $16123.45
  assertion result.gross_charge = $1303.54

#[test]
declaration scope Oracle_AplusBalearsGift_12:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_12:
  definition result.taxable_base equals $23999.99
  assertion result.gross_charge = $2040.00

#[test]
declaration scope Oracle_AplusBalearsGift_13:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_13:
  definition result.taxable_base equals $24000.00
  assertion result.gross_charge = $2040.00

#[test]
declaration scope Oracle_AplusBalearsGift_14:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_14:
  definition result.taxable_base equals $24000.01
  assertion result.gross_charge = $2040.00

#[test]
declaration scope Oracle_AplusBalearsGift_15:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_15:
  definition result.taxable_base equals $24123.45
  assertion result.gross_charge = $2052.59

#[test]
declaration scope Oracle_AplusBalearsGift_16:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_16:
  definition result.taxable_base equals $31999.99
  assertion result.gross_charge = $2856.00

#[test]
declaration scope Oracle_AplusBalearsGift_17:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_17:
  definition result.taxable_base equals $32000.00
  assertion result.gross_charge = $2856.00

#[test]
declaration scope Oracle_AplusBalearsGift_18:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_18:
  definition result.taxable_base equals $32000.01
  assertion result.gross_charge = $2856.00

#[test]
declaration scope Oracle_AplusBalearsGift_19:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_19:
  definition result.taxable_base equals $32123.45
  assertion result.gross_charge = $2869.64

#[test]
declaration scope Oracle_AplusBalearsGift_20:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_20:
  definition result.taxable_base equals $39999.99
  assertion result.gross_charge = $3740.00

#[test]
declaration scope Oracle_AplusBalearsGift_21:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_21:
  definition result.taxable_base equals $40000.00
  assertion result.gross_charge = $3740.00

#[test]
declaration scope Oracle_AplusBalearsGift_22:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_22:
  definition result.taxable_base equals $40000.01
  assertion result.gross_charge = $3740.00

#[test]
declaration scope Oracle_AplusBalearsGift_23:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_23:
  definition result.taxable_base equals $40123.45
  assertion result.gross_charge = $3754.69

#[test]
declaration scope Oracle_AplusBalearsGift_24:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_24:
  definition result.taxable_base equals $47999.99
  assertion result.gross_charge = $4692.00

#[test]
declaration scope Oracle_AplusBalearsGift_25:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_25:
  definition result.taxable_base equals $48000.00
  assertion result.gross_charge = $4692.00

#[test]
declaration scope Oracle_AplusBalearsGift_26:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_26:
  definition result.taxable_base equals $48000.01
  assertion result.gross_charge = $4692.00

#[test]
declaration scope Oracle_AplusBalearsGift_27:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_27:
  definition result.taxable_base equals $48123.45
  assertion result.gross_charge = $4707.74

#[test]
declaration scope Oracle_AplusBalearsGift_28:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_28:
  definition result.taxable_base equals $55999.99
  assertion result.gross_charge = $5712.00

#[test]
declaration scope Oracle_AplusBalearsGift_29:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_29:
  definition result.taxable_base equals $56000.00
  assertion result.gross_charge = $5712.00

#[test]
declaration scope Oracle_AplusBalearsGift_30:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_30:
  definition result.taxable_base equals $56000.01
  assertion result.gross_charge = $5712.00

#[test]
declaration scope Oracle_AplusBalearsGift_31:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_31:
  definition result.taxable_base equals $56123.45
  assertion result.gross_charge = $5728.79

#[test]
declaration scope Oracle_AplusBalearsGift_32:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_32:
  definition result.taxable_base equals $63999.99
  assertion result.gross_charge = $6800.00

#[test]
declaration scope Oracle_AplusBalearsGift_33:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_33:
  definition result.taxable_base equals $64000.00
  assertion result.gross_charge = $6800.00

#[test]
declaration scope Oracle_AplusBalearsGift_34:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_34:
  definition result.taxable_base equals $64000.01
  assertion result.gross_charge = $6800.00

#[test]
declaration scope Oracle_AplusBalearsGift_35:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_35:
  definition result.taxable_base equals $64123.45
  assertion result.gross_charge = $6817.84

#[test]
declaration scope Oracle_AplusBalearsGift_36:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_36:
  definition result.taxable_base equals $71999.99
  assertion result.gross_charge = $7956.00

#[test]
declaration scope Oracle_AplusBalearsGift_37:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_37:
  definition result.taxable_base equals $72000.00
  assertion result.gross_charge = $7956.00

#[test]
declaration scope Oracle_AplusBalearsGift_38:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_38:
  definition result.taxable_base equals $72000.01
  assertion result.gross_charge = $7956.00

#[test]
declaration scope Oracle_AplusBalearsGift_39:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_39:
  definition result.taxable_base equals $72123.45
  assertion result.gross_charge = $7974.89

#[test]
declaration scope Oracle_AplusBalearsGift_40:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_40:
  definition result.taxable_base equals $79999.99
  assertion result.gross_charge = $9180.00

#[test]
declaration scope Oracle_AplusBalearsGift_41:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_41:
  definition result.taxable_base equals $80000.00
  assertion result.gross_charge = $9180.00

#[test]
declaration scope Oracle_AplusBalearsGift_42:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_42:
  definition result.taxable_base equals $80000.01
  assertion result.gross_charge = $9180.00

#[test]
declaration scope Oracle_AplusBalearsGift_43:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_43:
  definition result.taxable_base equals $80123.45
  assertion result.gross_charge = $9199.94

#[test]
declaration scope Oracle_AplusBalearsGift_44:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_44:
  definition result.taxable_base equals $119999.99
  assertion result.gross_charge = $15640.00

#[test]
declaration scope Oracle_AplusBalearsGift_45:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_45:
  definition result.taxable_base equals $120000.00
  assertion result.gross_charge = $15640.00

#[test]
declaration scope Oracle_AplusBalearsGift_46:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_46:
  definition result.taxable_base equals $120000.01
  assertion result.gross_charge = $15640.00

#[test]
declaration scope Oracle_AplusBalearsGift_47:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_47:
  definition result.taxable_base equals $120123.45
  assertion result.gross_charge = $15663.09

#[test]
declaration scope Oracle_AplusBalearsGift_48:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_48:
  definition result.taxable_base equals $159999.99
  assertion result.gross_charge = $23120.00

#[test]
declaration scope Oracle_AplusBalearsGift_49:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_49:
  definition result.taxable_base equals $160000.00
  assertion result.gross_charge = $23120.00

#[test]
declaration scope Oracle_AplusBalearsGift_50:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_50:
  definition result.taxable_base equals $160000.01
  assertion result.gross_charge = $23120.00

#[test]
declaration scope Oracle_AplusBalearsGift_51:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_51:
  definition result.taxable_base equals $160123.45
  assertion result.gross_charge = $23146.23

#[test]
declaration scope Oracle_AplusBalearsGift_52:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_52:
  definition result.taxable_base equals $239999.99
  assertion result.gross_charge = $40120.00

#[test]
declaration scope Oracle_AplusBalearsGift_53:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_53:
  definition result.taxable_base equals $240000.00
  assertion result.gross_charge = $40120.00

#[test]
declaration scope Oracle_AplusBalearsGift_54:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_54:
  definition result.taxable_base equals $240000.01
  assertion result.gross_charge = $40120.00

#[test]
declaration scope Oracle_AplusBalearsGift_55:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_55:
  definition result.taxable_base equals $240123.45
  assertion result.gross_charge = $40151.48

#[test]
declaration scope Oracle_AplusBalearsGift_56:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_56:
  definition result.taxable_base equals $399999.99
  assertion result.gross_charge = $80920.00

#[test]
declaration scope Oracle_AplusBalearsGift_57:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_57:
  definition result.taxable_base equals $400000.00
  assertion result.gross_charge = $80920.00

#[test]
declaration scope Oracle_AplusBalearsGift_58:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_58:
  definition result.taxable_base equals $400000.01
  assertion result.gross_charge = $80920.00

#[test]
declaration scope Oracle_AplusBalearsGift_59:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_59:
  definition result.taxable_base equals $400123.45
  assertion result.gross_charge = $80956.73

#[test]
declaration scope Oracle_AplusBalearsGift_60:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_60:
  definition result.taxable_base equals $799999.99
  assertion result.gross_charge = $199920.00

#[test]
declaration scope Oracle_AplusBalearsGift_61:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_61:
  definition result.taxable_base equals $800000.00
  assertion result.gross_charge = $199920.00

#[test]
declaration scope Oracle_AplusBalearsGift_62:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_62:
  definition result.taxable_base equals $800000.01
  assertion result.gross_charge = $199920.00

#[test]
declaration scope Oracle_AplusBalearsGift_63:
  output result scope Aplusbalearsgift.AplusBalearsGift

scope Oracle_AplusBalearsGift_63:
  definition result.taxable_base equals $800123.45
  assertion result.gross_charge = $199961.97
```
