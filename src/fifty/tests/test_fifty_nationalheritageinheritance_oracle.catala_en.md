> Using Fifty_nationalheritageinheritance

```catala
#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase1:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $11,728.39

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase2:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase3:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals false
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase4:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals false
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase5:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase5:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase6:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase6:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.qualifying_heritage equals true
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase7:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase7:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.qualifying_heritage equals false
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase8:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase8:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.qualifying_heritage equals false
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase9:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase9:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase10:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase10:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase11:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase11:
  definition result.qualifying_value equals $0.09
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.09

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase12:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase12:
  definition result.qualifying_value equals $0.10
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase13:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase13:
  definition result.qualifying_value equals $0.11
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftyNationalHeritageInheritanceCase14:
  result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance

scope OracleFiftyNationalHeritageInheritanceCase14:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $95.00

```
