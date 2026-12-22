> Using Fifty_natureinheritance

```catala
#[test]
declaration scope Test_FiftyNatureInheritance_0:
  output result scope Fifty_natureinheritance.FiftyNatureInheritance
scope Test_FiftyNatureInheritance_0:
  definition result.qualifying_value equals $0.00
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyNatureInheritance_1:
  output result scope Fifty_natureinheritance.FiftyNatureInheritance
scope Test_FiftyNatureInheritance_1:
  definition result.qualifying_value equals $0.01
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyNatureInheritance_2:
  output result scope Fifty_natureinheritance.FiftyNatureInheritance
scope Test_FiftyNatureInheritance_2:
  definition result.qualifying_value equals $100.50
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $95.48
```

```catala
#[test]
declaration scope Test_FiftyNatureInheritance_3:
  output result scope Fifty_natureinheritance.FiftyNatureInheritance
scope Test_FiftyNatureInheritance_3:
  definition result.qualifying_value equals $1,234.56
  definition result.qualifying_relative equals true
  definition result.forest_land equals true
  definition result.protected_natural_area equals true
  definition result.natura_network equals true
  assertion result.reduction_amount = $1,172.83
```

```catala
#[test]
declaration scope Test_FiftyNatureInheritance_4:
  output result scope Fifty_natureinheritance.FiftyNatureInheritance
scope Test_FiftyNatureInheritance_4:
  definition result.qualifying_value equals $100.00
  definition result.qualifying_relative equals false
  definition result.forest_land equals false
  definition result.protected_natural_area equals false
  definition result.natura_network equals false
  assertion result.reduction_amount = $0.00
```
