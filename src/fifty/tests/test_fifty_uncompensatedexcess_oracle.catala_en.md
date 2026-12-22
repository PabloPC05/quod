> Using Fifty_uncompensatedexcess

```catala
#[test]
declaration scope OracleFiftyUncompensatedExcessCase1:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $12,345.67

#[test]
declaration scope OracleFiftyUncompensatedExcessCase2:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase3:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase4:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase5:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase5:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase6:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase6:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase7:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase7:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase8:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase8:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase9:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase9:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase10:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase10:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase11:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase11:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase12:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase12:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase13:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase13:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase14:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase14:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase15:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase15:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase16:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase16:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase17:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase17:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase18:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase18:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase19:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase19:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase20:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase20:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase21:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase21:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase22:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase22:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase23:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase23:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase24:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase24:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase25:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase25:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase26:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase26:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase27:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase27:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase28:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase28:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase29:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase29:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase30:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase30:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase31:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase31:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase32:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase32:
  definition result.qualifying_value equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase33:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase33:
  definition result.qualifying_value equals $0.00
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyUncompensatedExcessCase34:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase34:
  definition result.qualifying_value equals $0.01
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyUncompensatedExcessCase35:
  result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess

scope OracleFiftyUncompensatedExcessCase35:
  definition result.qualifying_value equals $100.00
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $100.00

```
