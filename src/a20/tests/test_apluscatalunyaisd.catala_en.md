> Using Apluscatalunyaisd

# Pruebas públicas AplusCatalunyaIsd

```catala
#[test]
declaration scope Check_AplusCatalunyaIsd_0:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_0:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusCatalunyaIsd_1:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_1:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Check_AplusCatalunyaIsd_2:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_2:
  definition result.taxable_base equals $100.00
  assertion result.gross_charge = $7.00

#[test]
declaration scope Check_AplusCatalunyaIsd_3:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_3:
  definition result.taxable_base equals $49,999.99
  assertion result.gross_charge = $3,500.00

#[test]
declaration scope Check_AplusCatalunyaIsd_4:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_4:
  definition result.taxable_base equals $50,000.00
  assertion result.gross_charge = $3,500.00

#[test]
declaration scope Check_AplusCatalunyaIsd_5:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_5:
  definition result.taxable_base equals $50,000.01
  assertion result.gross_charge = $3,500.00

#[test]
declaration scope Check_AplusCatalunyaIsd_6:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_6:
  definition result.taxable_base equals $50,100.00
  assertion result.gross_charge = $3,511.00

#[test]
declaration scope Check_AplusCatalunyaIsd_7:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_7:
  definition result.taxable_base equals $149,999.99
  assertion result.gross_charge = $14,500.00

#[test]
declaration scope Check_AplusCatalunyaIsd_8:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_8:
  definition result.taxable_base equals $150,000.00
  assertion result.gross_charge = $14,500.00

#[test]
declaration scope Check_AplusCatalunyaIsd_9:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_9:
  definition result.taxable_base equals $150,000.01
  assertion result.gross_charge = $14,500.00

#[test]
declaration scope Check_AplusCatalunyaIsd_10:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_10:
  definition result.taxable_base equals $150,100.00
  assertion result.gross_charge = $14,517.00

#[test]
declaration scope Check_AplusCatalunyaIsd_11:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_11:
  definition result.taxable_base equals $399,999.99
  assertion result.gross_charge = $57,000.00

#[test]
declaration scope Check_AplusCatalunyaIsd_12:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_12:
  definition result.taxable_base equals $400,000.00
  assertion result.gross_charge = $57,000.00

#[test]
declaration scope Check_AplusCatalunyaIsd_13:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_13:
  definition result.taxable_base equals $400,000.01
  assertion result.gross_charge = $57,000.00

#[test]
declaration scope Check_AplusCatalunyaIsd_14:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_14:
  definition result.taxable_base equals $400,100.00
  assertion result.gross_charge = $57,024.00

#[test]
declaration scope Check_AplusCatalunyaIsd_15:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_15:
  definition result.taxable_base equals $799,999.99
  assertion result.gross_charge = $153,000.00

#[test]
declaration scope Check_AplusCatalunyaIsd_16:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_16:
  definition result.taxable_base equals $800,000.00
  assertion result.gross_charge = $153,000.00

#[test]
declaration scope Check_AplusCatalunyaIsd_17:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_17:
  definition result.taxable_base equals $800,000.01
  assertion result.gross_charge = $153,000.00

#[test]
declaration scope Check_AplusCatalunyaIsd_18:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Check_AplusCatalunyaIsd_18:
  definition result.taxable_base equals $800,100.00
  assertion result.gross_charge = $153,032.00
```
