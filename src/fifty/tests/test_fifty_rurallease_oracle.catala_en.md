> Using Fifty_rurallease

```catala
#[test]
declaration scope OracleFiftyRuralLeaseCase1:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase1:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyRuralLeaseCase2:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase2:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase3:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase3:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase4:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase4:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase5:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase5:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals false
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase6:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase6:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals false
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase7:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase7:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals false
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase8:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase8:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals true
  definition result.farmer equals false
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase9:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase9:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase10:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase10:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase11:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase11:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals true
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase12:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase12:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals true
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase13:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase13:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals false
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase14:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase14:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals false
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase15:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase15:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals false
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase16:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase16:
  definition result.gross_tax equals $12,345.67
  definition result.rural_lease equals false
  definition result.farmer equals false
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase17:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase17:
  definition result.gross_tax equals $0.00
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLeaseCase18:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase18:
  definition result.gross_tax equals $0.01
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyRuralLeaseCase19:
  result scope Fifty_rurallease.FiftyRuralLease

scope OracleFiftyRuralLeaseCase19:
  definition result.gross_tax equals $100.00
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $100.00

```
