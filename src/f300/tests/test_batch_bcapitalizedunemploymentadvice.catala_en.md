> Using Batch_bcapitalizedunemploymentadvice

```catala
#[test]
declaration scope Test_BatchBCapitalizedUnemploymentAdvice_0:
  output result scope Batch_bcapitalizedunemploymentadvice.BatchBCapitalizedUnemploymentAdvice
scope Test_BatchBCapitalizedUnemploymentAdvice_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBCapitalizedUnemploymentAdvice_1:
  output result scope Batch_bcapitalizedunemploymentadvice.BatchBCapitalizedUnemploymentAdvice
scope Test_BatchBCapitalizedUnemploymentAdvice_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBCapitalizedUnemploymentAdvice_2:
  output result scope Batch_bcapitalizedunemploymentadvice.BatchBCapitalizedUnemploymentAdvice
scope Test_BatchBCapitalizedUnemploymentAdvice_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.19
```

```catala
#[test]
declaration scope Test_BatchBCapitalizedUnemploymentAdvice_3:
  output result scope Batch_bcapitalizedunemploymentadvice.BatchBCapitalizedUnemploymentAdvice
scope Test_BatchBCapitalizedUnemploymentAdvice_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $16.67
```

```catala
#[test]
declaration scope Test_BatchBCapitalizedUnemploymentAdvice_4:
  output result scope Batch_bcapitalizedunemploymentadvice.BatchBCapitalizedUnemploymentAdvice
scope Test_BatchBCapitalizedUnemploymentAdvice_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
