> Using Fifty_victiminheritance

```catala
#[test]
declaration scope Test_FiftyVictimInheritance_0:
  output result scope Fifty_victiminheritance.FiftyVictimInheritance
scope Test_FiftyVictimInheritance_0:
  definition result.qualifying_value equals $0.00
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVictimInheritance_1:
  output result scope Fifty_victiminheritance.FiftyVictimInheritance
scope Test_FiftyVictimInheritance_1:
  definition result.qualifying_value equals $0.01
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyVictimInheritance_2:
  output result scope Fifty_victiminheritance.FiftyVictimInheritance
scope Test_FiftyVictimInheritance_2:
  definition result.qualifying_value equals $100.50
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyVictimInheritance_3:
  output result scope Fifty_victiminheritance.FiftyVictimInheritance
scope Test_FiftyVictimInheritance_3:
  definition result.qualifying_value equals $1,234.56
  definition result.qualifying_relative equals true
  definition result.recognised_terrorism_victim equals true
  definition result.recognised_gender_violence_victim equals true
  assertion result.reduction_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyVictimInheritance_4:
  output result scope Fifty_victiminheritance.FiftyVictimInheritance
scope Test_FiftyVictimInheritance_4:
  definition result.qualifying_value equals $100.00
  definition result.qualifying_relative equals false
  definition result.recognised_terrorism_victim equals false
  definition result.recognised_gender_violence_victim equals false
  assertion result.reduction_amount = $0.00
```
