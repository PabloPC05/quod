> Using Batch_bassistanceminimumcomponent

```catala
#[test]
declaration scope Test_BatchBAssistanceMinimumComponent_0:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent
scope Test_BatchBAssistanceMinimumComponent_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBAssistanceMinimumComponent_1:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent
scope Test_BatchBAssistanceMinimumComponent_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBAssistanceMinimumComponent_2:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent
scope Test_BatchBAssistanceMinimumComponent_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.56
```

```catala
#[test]
declaration scope Test_BatchBAssistanceMinimumComponent_3:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent
scope Test_BatchBAssistanceMinimumComponent_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $50.00
```

```catala
#[test]
declaration scope Test_BatchBAssistanceMinimumComponent_4:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent
scope Test_BatchBAssistanceMinimumComponent_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
