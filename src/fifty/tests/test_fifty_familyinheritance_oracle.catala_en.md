> Using Fifty_familyinheritance

```catala
#[test]
declaration scope OracleFiftyFamilyInheritanceCase1:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase1:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $12,222.21

#[test]
declaration scope OracleFiftyFamilyInheritanceCase2:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase2:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase3:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase3:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals false
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase4:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase4:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals false
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase5:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase5:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase6:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase6:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one_or_two equals true
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase7:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase7:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one_or_two equals false
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase8:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase8:
  definition result.gross_tax equals $12,345.67
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one_or_two equals false
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase9:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase9:
  definition result.gross_tax equals $0.00
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFamilyInheritanceCase10:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase10:
  definition result.gross_tax equals $0.01
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyFamilyInheritanceCase11:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase11:
  definition result.gross_tax equals $0.49
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.49

#[test]
declaration scope OracleFiftyFamilyInheritanceCase12:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase12:
  definition result.gross_tax equals $0.50
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyFamilyInheritanceCase13:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase13:
  definition result.gross_tax equals $0.51
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyFamilyInheritanceCase14:
  result scope Fifty_familyinheritance.FiftyFamilyInheritance

scope OracleFiftyFamilyInheritanceCase14:
  definition result.gross_tax equals $100.00
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $99.00

```
