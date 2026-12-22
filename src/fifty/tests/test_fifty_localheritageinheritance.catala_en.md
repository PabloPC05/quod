> Using Fifty_localheritageinheritance

```catala
#[test]
declaration scope Test_FiftyLocalHeritageInheritance_0:
  output result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance
scope Test_FiftyLocalHeritageInheritance_0:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageInheritance_1:
  output result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance
scope Test_FiftyLocalHeritageInheritance_1:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageInheritance_2:
  output result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance
scope Test_FiftyLocalHeritageInheritance_2:
  definition result.qualifying_value equals $100.50
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageInheritance_3:
  output result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance
scope Test_FiftyLocalHeritageInheritance_3:
  definition result.qualifying_value equals $1,234.56
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  assertion result.reduction_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageInheritance_4:
  output result scope Fifty_localheritageinheritance.FiftyLocalHeritageInheritance
scope Test_FiftyLocalHeritageInheritance_4:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals false
  assertion result.reduction_amount = $0.00
```
