> Using Fifty_localheritageinheritance

```catala
#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase1:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $12,222.21

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase2:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase3:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals false
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase4:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals false
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase5:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase5:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase6:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase6:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals true
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase7:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase7:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase8:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase8:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase9:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase9:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase10:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase10:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase11:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase11:
  definition result.qualifying_value equals $0.49
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.49

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase12:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase12:
  definition result.qualifying_value equals $0.50
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase13:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase13:
  definition result.qualifying_value equals $0.51
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyLocalHeritageInheritanceCase14:
  result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance

scope OracleFiftyLocalHeritageInheritanceCase14:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $99.00

```
