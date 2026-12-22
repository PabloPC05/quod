> Using Apluscatalunyamultiplier

# Pruebas públicas AplusCatalunyaMultiplier

```catala
#[test]
declaration scope Check_AplusCatalunyaMultiplier_0:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_0:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_1:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_1:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.01
  definition result.kinship_group equals 1
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_2:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_2:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $499,999.99
  definition result.kinship_group equals 1
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_3:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_3:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_4:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_4:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.01
  definition result.kinship_group equals 1
  assertion result.tax_charge = $11,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_5:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_5:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $1,999,999.99
  definition result.kinship_group equals 1
  assertion result.tax_charge = $11,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_6:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_6:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $11,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_7:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_7:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.01
  definition result.kinship_group equals 1
  assertion result.tax_charge = $11,500.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_8:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_8:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $3,999,999.99
  definition result.kinship_group equals 1
  assertion result.tax_charge = $11,500.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_9:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_9:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $11,500.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_10:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_10:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.01
  definition result.kinship_group equals 1
  assertion result.tax_charge = $12,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_11:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_11:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_12:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_12:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.01
  definition result.kinship_group equals 2
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_13:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_13:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $499,999.99
  definition result.kinship_group equals 2
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_14:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_14:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $10,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_15:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_15:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.01
  definition result.kinship_group equals 2
  assertion result.tax_charge = $11,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_16:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_16:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $1,999,999.99
  definition result.kinship_group equals 2
  assertion result.tax_charge = $11,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_17:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_17:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $11,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_18:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_18:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.01
  definition result.kinship_group equals 2
  assertion result.tax_charge = $11,500.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_19:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_19:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $3,999,999.99
  definition result.kinship_group equals 2
  assertion result.tax_charge = $11,500.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_20:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_20:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $11,500.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_21:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_21:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.01
  definition result.kinship_group equals 2
  assertion result.tax_charge = $12,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_22:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_22:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_23:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_23:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.01
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_24:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_24:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $499,999.99
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_25:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_25:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_26:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_26:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.01
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_27:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_27:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $1,999,999.99
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_28:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_28:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_29:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_29:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.01
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_30:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_30:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $3,999,999.99
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_31:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_31:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_32:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_32:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.01
  definition result.kinship_group equals 3
  assertion result.tax_charge = $15,882.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_33:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_33:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_34:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_34:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $0.01
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_35:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_35:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $499,999.99
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_36:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_36:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_37:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_37:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $500,000.01
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_38:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_38:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $1,999,999.99
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_39:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_39:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_40:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_40:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $2,000,000.01
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_41:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_41:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $3,999,999.99
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_42:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_42:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00

#[test]
declaration scope Check_AplusCatalunyaMultiplier_43:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Check_AplusCatalunyaMultiplier_43:
  definition result.gross_charge equals $10,000.00
  definition result.prior_wealth equals $4,000,000.01
  definition result.kinship_group equals 4
  assertion result.tax_charge = $20,000.00
```
