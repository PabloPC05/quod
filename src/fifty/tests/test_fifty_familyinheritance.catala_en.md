> Using Fifty_familyinheritance

```catala
#[test]
declaration scope Test_FiftyFamilyInheritance_0:
  output result scope Fifty_familyinheritance.FiftyFamilyInheritance
scope Test_FiftyFamilyInheritance_0:
  definition result.gross_tax equals $0.00
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyFamilyInheritance_1:
  output result scope Fifty_familyinheritance.FiftyFamilyInheritance
scope Test_FiftyFamilyInheritance_1:
  definition result.gross_tax equals $0.01
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyFamilyInheritance_2:
  output result scope Fifty_familyinheritance.FiftyFamilyInheritance
scope Test_FiftyFamilyInheritance_2:
  definition result.gross_tax equals $100.50
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyFamilyInheritance_3:
  output result scope Fifty_familyinheritance.FiftyFamilyInheritance
scope Test_FiftyFamilyInheritance_3:
  definition result.gross_tax equals $1,234.56
  definition result.inheritance_or_life_insurance equals true
  definition result.group_one_or_two equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyFamilyInheritance_4:
  output result scope Fifty_familyinheritance.FiftyFamilyInheritance
scope Test_FiftyFamilyInheritance_4:
  definition result.gross_tax equals $100.00
  definition result.inheritance_or_life_insurance equals false
  definition result.group_one_or_two equals false
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00
```
