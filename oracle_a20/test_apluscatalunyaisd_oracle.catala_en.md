> Using Apluscatalunyaisd

```catala
#[test]
declaration scope Oracle_AplusCatalunyaIsd_1:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_1:
  definition result.taxable_base equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_2:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_2:
  definition result.taxable_base equals $0.01
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_3:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_3:
  definition result.taxable_base equals $123.45
  assertion result.gross_charge = $8.64

#[test]
declaration scope Oracle_AplusCatalunyaIsd_4:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_4:
  definition result.taxable_base equals $49999.99
  assertion result.gross_charge = $3500.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_5:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_5:
  definition result.taxable_base equals $50000.00
  assertion result.gross_charge = $3500.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_6:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_6:
  definition result.taxable_base equals $50000.01
  assertion result.gross_charge = $3500.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_7:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_7:
  definition result.taxable_base equals $50123.45
  assertion result.gross_charge = $3513.58

#[test]
declaration scope Oracle_AplusCatalunyaIsd_8:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_8:
  definition result.taxable_base equals $149999.99
  assertion result.gross_charge = $14500.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_9:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_9:
  definition result.taxable_base equals $150000.00
  assertion result.gross_charge = $14500.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_10:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_10:
  definition result.taxable_base equals $150000.01
  assertion result.gross_charge = $14500.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_11:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_11:
  definition result.taxable_base equals $150123.45
  assertion result.gross_charge = $14520.99

#[test]
declaration scope Oracle_AplusCatalunyaIsd_12:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_12:
  definition result.taxable_base equals $399999.99
  assertion result.gross_charge = $57000.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_13:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_13:
  definition result.taxable_base equals $400000.00
  assertion result.gross_charge = $57000.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_14:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_14:
  definition result.taxable_base equals $400000.01
  assertion result.gross_charge = $57000.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_15:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_15:
  definition result.taxable_base equals $400123.45
  assertion result.gross_charge = $57029.63

#[test]
declaration scope Oracle_AplusCatalunyaIsd_16:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_16:
  definition result.taxable_base equals $799999.99
  assertion result.gross_charge = $153000.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_17:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_17:
  definition result.taxable_base equals $800000.00
  assertion result.gross_charge = $153000.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_18:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_18:
  definition result.taxable_base equals $800000.01
  assertion result.gross_charge = $153000.00

#[test]
declaration scope Oracle_AplusCatalunyaIsd_19:
  output result scope Apluscatalunyaisd.AplusCatalunyaIsd

scope Oracle_AplusCatalunyaIsd_19:
  definition result.taxable_base equals $800123.45
  assertion result.gross_charge = $153039.50
```
