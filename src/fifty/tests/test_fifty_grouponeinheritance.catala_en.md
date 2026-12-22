> Using Fifty_grouponeinheritance

```catala
#[test]
declaration scope Test_FiftyGroupOneInheritance_0:
  output result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance
scope Test_FiftyGroupOneInheritance_0:
  definition result.gross_tax equals $0.00
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyGroupOneInheritance_1:
  output result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance
scope Test_FiftyGroupOneInheritance_1:
  definition result.gross_tax equals $0.01
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyGroupOneInheritance_2:
  output result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance
scope Test_FiftyGroupOneInheritance_2:
  definition result.gross_tax equals $100.50
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyGroupOneInheritance_3:
  output result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance
scope Test_FiftyGroupOneInheritance_3:
  definition result.gross_tax equals $1,234.56
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one equals true
  assertion result.relief_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyGroupOneInheritance_4:
  output result scope Fifty_grouponeinheritance.FiftyGroupOneInheritance
scope Test_FiftyGroupOneInheritance_4:
  definition result.gross_tax equals $100.00
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one equals false
  assertion result.relief_amount = $0.00
```
