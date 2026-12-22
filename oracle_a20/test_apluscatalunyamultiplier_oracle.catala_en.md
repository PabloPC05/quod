> Using Apluscatalunyamultiplier

```catala
#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_1:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_1:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $123.45

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_2:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_2:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $123.45

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_3:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_3:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_4:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_4:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_5:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_5:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $499999.99
  definition result.kinship_group equals 1
  assertion result.tax_charge = $123.45

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_6:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_6:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $499999.99
  definition result.kinship_group equals 2
  assertion result.tax_charge = $123.45

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_7:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_7:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $499999.99
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_8:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_8:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $499999.99
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_9:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_9:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $123.45

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_10:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_10:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $123.45

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_11:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_11:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_12:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_12:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_13:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_13:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.01
  definition result.kinship_group equals 1
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_14:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_14:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.01
  definition result.kinship_group equals 2
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_15:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_15:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.01
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_16:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_16:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.01
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_17:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_17:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.02
  definition result.kinship_group equals 1
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_18:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_18:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.02
  definition result.kinship_group equals 2
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_19:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_19:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.02
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_20:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_20:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $500000.02
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_21:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_21:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $1999999.99
  definition result.kinship_group equals 1
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_22:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_22:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $1999999.99
  definition result.kinship_group equals 2
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_23:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_23:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $1999999.99
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_24:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_24:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $1999999.99
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_25:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_25:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_26:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_26:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $135.80

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_27:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_27:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_28:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_28:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_29:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_29:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.01
  definition result.kinship_group equals 1
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_30:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_30:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.01
  definition result.kinship_group equals 2
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_31:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_31:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.01
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_32:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_32:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.01
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_33:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_33:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.02
  definition result.kinship_group equals 1
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_34:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_34:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.02
  definition result.kinship_group equals 2
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_35:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_35:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.02
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_36:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_36:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $2000000.02
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_37:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_37:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $3999999.99
  definition result.kinship_group equals 1
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_38:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_38:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $3999999.99
  definition result.kinship_group equals 2
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_39:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_39:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $3999999.99
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_40:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_40:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $3999999.99
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_41:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_41:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.00
  definition result.kinship_group equals 1
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_42:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_42:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.00
  definition result.kinship_group equals 2
  assertion result.tax_charge = $141.97

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_43:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_43:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_44:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_44:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.00
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_45:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_45:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.01
  definition result.kinship_group equals 1
  assertion result.tax_charge = $148.14

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_46:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_46:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.01
  definition result.kinship_group equals 2
  assertion result.tax_charge = $148.14

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_47:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_47:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.01
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_48:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_48:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.01
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_49:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_49:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.02
  definition result.kinship_group equals 1
  assertion result.tax_charge = $148.14

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_50:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_50:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.02
  definition result.kinship_group equals 2
  assertion result.tax_charge = $148.14

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_51:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_51:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.02
  definition result.kinship_group equals 3
  assertion result.tax_charge = $196.06

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_52:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_52:
  definition result.gross_charge equals $123.45
  definition result.prior_wealth equals $4000000.02
  definition result.kinship_group equals 4
  assertion result.tax_charge = $246.90

#[test]
declaration scope Oracle_AplusCatalunyaMultiplier_53:
  output result scope Apluscatalunyamultiplier.AplusCatalunyaMultiplier

scope Oracle_AplusCatalunyaMultiplier_53:
  definition result.gross_charge equals $0.00
  definition result.prior_wealth equals $0.00
  definition result.kinship_group equals 3
  assertion result.tax_charge = $0.00
```
