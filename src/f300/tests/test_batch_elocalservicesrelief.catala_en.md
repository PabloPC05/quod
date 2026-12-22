> Using Batch_elocalservicesrelief

```catala
#[test]
declaration scope Test_BatchELocalServicesRelief_0:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief
scope Test_BatchELocalServicesRelief_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchELocalServicesRelief_1:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief
scope Test_BatchELocalServicesRelief_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchELocalServicesRelief_2:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief
scope Test_BatchELocalServicesRelief_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.24
```

```catala
#[test]
declaration scope Test_BatchELocalServicesRelief_3:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief
scope Test_BatchELocalServicesRelief_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $110.00
```

```catala
#[test]
declaration scope Test_BatchELocalServicesRelief_4:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief
scope Test_BatchELocalServicesRelief_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
