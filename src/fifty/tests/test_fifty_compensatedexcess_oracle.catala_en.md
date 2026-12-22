> Using Fifty_compensatedexcess

```catala
#[test]
declaration scope OracleFiftyCompensatedExcessCase1:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase1:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyCompensatedExcessCase2:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase2:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase3:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase3:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase4:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase4:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase5:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase5:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase6:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase6:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase7:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase7:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase8:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase8:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase9:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase9:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase10:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase10:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase11:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase11:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase12:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase12:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase13:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase13:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase14:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase14:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase15:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase15:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase16:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase16:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase17:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase17:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase18:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase18:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase19:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase19:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase20:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase20:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase21:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase21:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase22:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase22:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase23:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase23:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase24:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase24:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase25:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase25:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase26:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase26:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase27:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase27:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase28:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase28:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase29:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase29:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase30:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase30:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase31:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase31:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase32:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase32:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase33:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase33:
  definition result.gross_tax equals $0.00
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCompensatedExcessCase34:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase34:
  definition result.gross_tax equals $0.01
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyCompensatedExcessCase35:
  result scope Fifty_compensatedexcess.FiftyCompensatedExcess

scope OracleFiftyCompensatedExcessCase35:
  definition result.gross_tax equals $100.00
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $100.00

```
