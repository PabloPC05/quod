> Using Fifty_grouponeinheritance

```catala
#[test]
declaration scope OracleFiftyGroupOneInheritanceCase1:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase1:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $12,222.21

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase2:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase2:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase3:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase3:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase4:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase4:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase5:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase5:
  definition result.gross_tax equals $0.00
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase6:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase6:
  definition result.gross_tax equals $0.01
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase7:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase7:
  definition result.gross_tax equals $0.49
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $0.49

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase8:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase8:
  definition result.gross_tax equals $0.50
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase9:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase9:
  definition result.gross_tax equals $0.51
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyGroupOneInheritanceCase10:
  result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance

scope OracleFiftyGroupOneInheritanceCase10:
  definition result.gross_tax equals $100.00
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $99.00

```
