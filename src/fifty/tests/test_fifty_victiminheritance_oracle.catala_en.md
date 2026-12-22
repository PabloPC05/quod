> Using Fifty_victiminheritance

```catala
#[test]
declaration scope OracleFiftyVictimInheritanceCase1:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $12,345.67

#[test]
declaration scope OracleFiftyVictimInheritanceCase2:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals false
  assertion result.reduction_amount = $12,345.67

#[test]
declaration scope OracleFiftyVictimInheritanceCase3:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals false
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $12,345.67

#[test]
declaration scope OracleFiftyVictimInheritanceCase4:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals false
  definition result.recognised_gender_violence_victim equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyVictimInheritanceCase5:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase5:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyVictimInheritanceCase6:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase6:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyVictimInheritanceCase7:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase7:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.recognised_terrorism_victim equals false
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyVictimInheritanceCase8:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase8:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.recognised_terrorism_victim equals false
  definition result.recognised_gender_violence_victim equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyVictimInheritanceCase9:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase9:
  definition result.qualifying_value equals $0.00
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyVictimInheritanceCase10:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase10:
  definition result.qualifying_value equals $0.01
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyVictimInheritanceCase11:
  result scope Fifty_victiminheritance.FiftyVictimInheritance

scope OracleFiftyVictimInheritanceCase11:
  definition result.qualifying_value equals $100.00
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $100.00

```
