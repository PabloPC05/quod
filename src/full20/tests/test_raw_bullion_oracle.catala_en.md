> Using Raw_bullion

```catala

#[test]
declaration scope Oracle_RawBullion_1:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_1:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 1.0
  definition result.actual_weight equals 1.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_2:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_2:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_3:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_3:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 0.99
  definition result.actual_weight equals 0.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_4:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_4:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 1.01
  definition result.actual_weight equals 1.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_5:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_5:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 500.0
  definition result.actual_weight equals 500.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_6:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_6:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_7:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_7:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 499.99
  definition result.actual_weight equals 499.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_8:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_8:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 500.01
  definition result.actual_weight equals 500.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_9:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_9:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 250.0
  definition result.actual_weight equals 250.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_10:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_10:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_11:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_11:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 249.99
  definition result.actual_weight equals 249.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_12:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_12:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 250.01
  definition result.actual_weight equals 250.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_13:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_13:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 100.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_14:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_14:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_15:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_15:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 99.99
  definition result.actual_weight equals 99.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_16:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_16:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.01
  definition result.actual_weight equals 100.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_17:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_17:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 50.0
  definition result.actual_weight equals 50.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_18:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_18:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_19:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_19:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 49.99
  definition result.actual_weight equals 49.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_20:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_20:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 50.01
  definition result.actual_weight equals 50.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_21:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_21:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 20.0
  definition result.actual_weight equals 20.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_22:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_22:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_23:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_23:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 19.99
  definition result.actual_weight equals 19.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_24:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_24:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 20.01
  definition result.actual_weight equals 20.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_25:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_25:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 10.0
  definition result.actual_weight equals 10.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_26:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_26:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_27:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_27:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 9.99
  definition result.actual_weight equals 9.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_28:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_28:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 10.01
  definition result.actual_weight equals 10.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_29:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_29:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 5.0
  definition result.actual_weight equals 5.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_30:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_30:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_31:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_31:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 4.99
  definition result.actual_weight equals 4.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_32:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_32:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 5.01
  definition result.actual_weight equals 5.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_33:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_33:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 2.5
  definition result.actual_weight equals 2.5
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_34:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_34:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_35:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_35:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 2.49
  definition result.actual_weight equals 2.49
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_36:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_36:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 2.51
  definition result.actual_weight equals 2.51
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_37:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_37:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 2.0
  definition result.actual_weight equals 2.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_38:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_38:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_39:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_39:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 1.99
  definition result.actual_weight equals 1.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_40:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_40:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 2.01
  definition result.actual_weight equals 2.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_41:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_41:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 100.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_42:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_42:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_43:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_43:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 99.99
  definition result.actual_weight equals 99.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_44:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_44:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 100.01
  definition result.actual_weight equals 100.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_45:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_45:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 10.0
  definition result.actual_weight equals 10.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_46:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_46:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_47:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_47:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 9.99
  definition result.actual_weight equals 9.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_48:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_48:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 10.01
  definition result.actual_weight equals 10.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_49:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_49:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 5.0
  definition result.actual_weight equals 5.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_50:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_50:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_51:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_51:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 4.99
  definition result.actual_weight equals 4.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_52:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_52:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 5.01
  definition result.actual_weight equals 5.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_53:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_53:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 1.0
  definition result.actual_weight equals 1.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_54:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_54:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_55:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_55:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.99
  definition result.actual_weight equals 0.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_56:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_56:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 1.01
  definition result.actual_weight equals 1.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_57:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_57:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.5
  definition result.actual_weight equals 0.5
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_58:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_58:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_59:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_59:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.49
  definition result.actual_weight equals 0.49
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_60:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_60:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.51
  definition result.actual_weight equals 0.51
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_61:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_61:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.25
  definition result.actual_weight equals 0.25
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_62:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_62:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_63:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_63:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.24
  definition result.actual_weight equals 0.24
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_64:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_64:
  definition result.weight_unit equals 3
  definition result.nominal_weight equals 0.26
  definition result.actual_weight equals 0.26
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_65:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_65:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 10.0
  definition result.actual_weight equals 10.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_66:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_66:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_67:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_67:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 9.99
  definition result.actual_weight equals 9.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_68:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_68:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 10.01
  definition result.actual_weight equals 10.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_69:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_69:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 5.0
  definition result.actual_weight equals 5.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_70:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_70:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_71:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_71:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 4.99
  definition result.actual_weight equals 4.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_72:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_72:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 5.01
  definition result.actual_weight equals 5.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_73:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_73:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 1.0
  definition result.actual_weight equals 1.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_74:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_74:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_75:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_75:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 0.99
  definition result.actual_weight equals 0.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_76:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_76:
  definition result.weight_unit equals 4
  definition result.nominal_weight equals 1.01
  definition result.actual_weight equals 1.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_77:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_77:
  definition result.weight_unit equals 5
  definition result.nominal_weight equals 10.0
  definition result.actual_weight equals 10.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_78:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_78:
  definition result.weight_unit equals 5
  definition result.nominal_weight equals 0.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_79:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_79:
  definition result.weight_unit equals 5
  definition result.nominal_weight equals 9.99
  definition result.actual_weight equals 9.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_80:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_80:
  definition result.weight_unit equals 5
  definition result.nominal_weight equals 10.01
  definition result.actual_weight equals 10.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_81:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_81:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.5
  definition result.actual_weight equals 12.5
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_82:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_82:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.5
  definition result.actual_weight equals 12.5
  definition result.pure_gold equals 349.99
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_83:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_83:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.5
  definition result.actual_weight equals 12.5
  definition result.pure_gold equals 350.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_84:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_84:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.5
  definition result.actual_weight equals 12.5
  definition result.pure_gold equals 350.01
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_85:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_85:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.5
  definition result.actual_weight equals 12.5
  definition result.pure_gold equals 429.99
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_86:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_86:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.5
  definition result.actual_weight equals 12.5
  definition result.pure_gold equals 430.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_87:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_87:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.5
  definition result.actual_weight equals 12.5
  definition result.pure_gold equals 430.01
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_88:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_88:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.49
  definition result.actual_weight equals 12.49
  definition result.pure_gold equals 400.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_89:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_89:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.51
  definition result.actual_weight equals 12.51
  definition result.pure_gold equals 400.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = false
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_90:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_90:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 0.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals false
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_91:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_91:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 97.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals false
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_92:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_92:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 98.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals false
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_93:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_93:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 98.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals false
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_94:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_94:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 101.99
  definition result.pure_gold equals 0.0
  definition result.is_bar equals false
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_95:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_95:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 102.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals false
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_96:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_96:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 102.01
  definition result.pure_gold equals 0.0
  definition result.is_bar equals false
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = false
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_97:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_97:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 100.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 0.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_98:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_98:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 100.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 994.99
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = false

#[test]
declaration scope Oracle_RawBullion_99:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_99:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 100.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.0
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true

#[test]
declaration scope Oracle_RawBullion_100:
  output result scope Raw_bullion.RawBullion

scope Oracle_RawBullion_100:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.0
  definition result.actual_weight equals 100.0
  definition result.pure_gold equals 0.0
  definition result.is_bar equals true
  definition result.fineness equals 995.01
  assertion result.listed_weight = true
  assertion result.accepted_weight = true
  assertion result.investment_gold = true
```
