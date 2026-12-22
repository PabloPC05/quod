> Using Batch_erevaluationfine

```catala
#[test]
declaration scope Test_BatchERevaluationFine_0:
  output result scope Batch_erevaluationfine.BatchERevaluationFine
scope Test_BatchERevaluationFine_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchERevaluationFine_1:
  output result scope Batch_erevaluationfine.BatchERevaluationFine
scope Test_BatchERevaluationFine_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchERevaluationFine_2:
  output result scope Batch_erevaluationfine.BatchERevaluationFine
scope Test_BatchERevaluationFine_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.06
```

```catala
#[test]
declaration scope Test_BatchERevaluationFine_3:
  output result scope Batch_erevaluationfine.BatchERevaluationFine
scope Test_BatchERevaluationFine_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $5.56
```

```catala
#[test]
declaration scope Test_BatchERevaluationFine_4:
  output result scope Batch_erevaluationfine.BatchERevaluationFine
scope Test_BatchERevaluationFine_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
