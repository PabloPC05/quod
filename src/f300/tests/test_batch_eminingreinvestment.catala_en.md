> Using Batch_eminingreinvestment

```catala
#[test]
declaration scope Test_BatchEMiningReinvestment_0:
  output result scope Batch_eminingreinvestment.BatchEMiningReinvestment
scope Test_BatchEMiningReinvestment_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEMiningReinvestment_1:
  output result scope Batch_eminingreinvestment.BatchEMiningReinvestment
scope Test_BatchEMiningReinvestment_1:
  definition result.measure equals 9
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEMiningReinvestment_2:
  output result scope Batch_eminingreinvestment.BatchEMiningReinvestment
scope Test_BatchEMiningReinvestment_2:
  definition result.measure equals 10
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEMiningReinvestment_3:
  output result scope Batch_eminingreinvestment.BatchEMiningReinvestment
scope Test_BatchEMiningReinvestment_3:
  definition result.measure equals 11
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEMiningReinvestment_4:
  output result scope Batch_eminingreinvestment.BatchEMiningReinvestment
scope Test_BatchEMiningReinvestment_4:
  definition result.measure equals 11
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
