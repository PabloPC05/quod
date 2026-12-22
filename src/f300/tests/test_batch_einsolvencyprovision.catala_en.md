> Using Batch_einsolvencyprovision

```catala
#[test]
declaration scope Test_BatchEInsolvencyProvision_0:
  output result scope Batch_einsolvencyprovision.BatchEInsolvencyProvision
scope Test_BatchEInsolvencyProvision_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchEInsolvencyProvision_1:
  output result scope Batch_einsolvencyprovision.BatchEInsolvencyProvision
scope Test_BatchEInsolvencyProvision_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchEInsolvencyProvision_2:
  output result scope Batch_einsolvencyprovision.BatchEInsolvencyProvision
scope Test_BatchEInsolvencyProvision_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchEInsolvencyProvision_3:
  output result scope Batch_einsolvencyprovision.BatchEInsolvencyProvision
scope Test_BatchEInsolvencyProvision_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $1.11
```

```catala
#[test]
declaration scope Test_BatchEInsolvencyProvision_4:
  output result scope Batch_einsolvencyprovision.BatchEInsolvencyProvision
scope Test_BatchEInsolvencyProvision_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
