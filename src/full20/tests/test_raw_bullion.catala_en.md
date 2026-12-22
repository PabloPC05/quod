> Using Raw_bullion

```catala
#[test]
declaration scope Check_RawBullion_0:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_0:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.50000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 999.00000000
  assertion result.investment_gold = false

#[test]
declaration scope Check_RawBullion_1:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_1:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.50000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 349.99000000
  definition result.is_bar equals true
  definition result.fineness equals 999.00000000
  assertion result.investment_gold = false

#[test]
declaration scope Check_RawBullion_2:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_2:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.50000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 350.00000000
  definition result.is_bar equals true
  definition result.fineness equals 999.00000000
  assertion result.investment_gold = true

#[test]
declaration scope Check_RawBullion_3:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_3:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.50000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 350.01000000
  definition result.is_bar equals true
  definition result.fineness equals 999.00000000
  assertion result.investment_gold = true

#[test]
declaration scope Check_RawBullion_4:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_4:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.50000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 429.99000000
  definition result.is_bar equals true
  definition result.fineness equals 999.00000000
  assertion result.investment_gold = true

#[test]
declaration scope Check_RawBullion_5:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_5:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.50000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 430.00000000
  definition result.is_bar equals true
  definition result.fineness equals 999.00000000
  assertion result.investment_gold = true

#[test]
declaration scope Check_RawBullion_6:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_6:
  definition result.weight_unit equals 1
  definition result.nominal_weight equals 12.50000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 430.01000000
  definition result.is_bar equals true
  definition result.fineness equals 999.00000000
  assertion result.investment_gold = false

#[test]
declaration scope Check_RawBullion_7:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_7:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 100.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 0.00000000
  assertion result.investment_gold = false

#[test]
declaration scope Check_RawBullion_8:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_8:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 100.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 994.99000000
  assertion result.investment_gold = false

#[test]
declaration scope Check_RawBullion_9:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_9:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 100.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.investment_gold = true

#[test]
declaration scope Check_RawBullion_10:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_10:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 100.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.01000000
  assertion result.investment_gold = true

#[test]
declaration scope Check_RawBullion_11:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_11:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 0.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.accepted_weight = false

#[test]
declaration scope Check_RawBullion_12:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_12:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 97.99000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.accepted_weight = false

#[test]
declaration scope Check_RawBullion_13:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_13:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 98.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.accepted_weight = true

#[test]
declaration scope Check_RawBullion_14:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_14:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 98.01000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.accepted_weight = true

#[test]
declaration scope Check_RawBullion_15:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_15:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 101.99000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.accepted_weight = true

#[test]
declaration scope Check_RawBullion_16:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_16:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 102.00000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.accepted_weight = true

#[test]
declaration scope Check_RawBullion_17:
  output result scope Raw_bullion.RawBullion
scope Check_RawBullion_17:
  definition result.weight_unit equals 2
  definition result.nominal_weight equals 100.00000000
  definition result.actual_weight equals 102.01000000
  definition result.pure_gold equals 0.00000000
  definition result.is_bar equals true
  definition result.fineness equals 995.00000000
  assertion result.accepted_weight = false

```
