> Using Fifty_priorityfarm

```catala
#[test]
declaration scope Test_FiftyPriorityFarm_0:
  output result scope Fifty_priorityfarm.FiftyPriorityFarm
scope Test_FiftyPriorityFarm_0:
  definition result.taxable_base equals $0.00
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyPriorityFarm_1:
  output result scope Fifty_priorityfarm.FiftyPriorityFarm
scope Test_FiftyPriorityFarm_1:
  definition result.taxable_base equals $0.01
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyPriorityFarm_2:
  output result scope Fifty_priorityfarm.FiftyPriorityFarm
scope Test_FiftyPriorityFarm_2:
  definition result.taxable_base equals $100.50
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $4.02
```

```catala
#[test]
declaration scope Test_FiftyPriorityFarm_3:
  output result scope Fifty_priorityfarm.FiftyPriorityFarm
scope Test_FiftyPriorityFarm_3:
  definition result.taxable_base equals $1,234.56
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $49.38
```

```catala
#[test]
declaration scope Test_FiftyPriorityFarm_4:
  output result scope Fifty_priorityfarm.FiftyPriorityFarm
scope Test_FiftyPriorityFarm_4:
  definition result.taxable_base equals $100.00
  definition result.whole_priority_farm_transfer equals false
  assertion result.tax_amount = $0.00
```
