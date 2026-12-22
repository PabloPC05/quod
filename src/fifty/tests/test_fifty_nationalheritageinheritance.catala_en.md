> Using Fifty_nationalheritageinheritance

```catala
#[test]
declaration scope Test_FiftyNationalHeritageInheritance_0:
  output result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance
scope Test_FiftyNationalHeritageInheritance_0:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyNationalHeritageInheritance_1:
  output result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance
scope Test_FiftyNationalHeritageInheritance_1:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyNationalHeritageInheritance_2:
  output result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance
scope Test_FiftyNationalHeritageInheritance_2:
  definition result.qualifying_value equals $100.50
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $95.48
```

```catala
#[test]
declaration scope Test_FiftyNationalHeritageInheritance_3:
  output result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance
scope Test_FiftyNationalHeritageInheritance_3:
  definition result.qualifying_value equals $1,234.56
  definition result.spouse_or_descendant equals true
  definition result.qualifying_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $1,172.83
```

```catala
#[test]
declaration scope Test_FiftyNationalHeritageInheritance_4:
  output result scope Fifty_nationalheritageinheritance.FiftyNationalHeritageInheritance
scope Test_FiftyNationalHeritageInheritance_4:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.qualifying_heritage equals false
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00
```
