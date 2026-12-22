> Using Batch_clossreductionobstacle

```catala
#[test]
declaration scope Test_BatchCLossReductionObstacle_0:
  output result scope Batch_clossreductionobstacle.BatchCLossReductionObstacle
scope Test_BatchCLossReductionObstacle_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLossReductionObstacle_1:
  output result scope Batch_clossreductionobstacle.BatchCLossReductionObstacle
scope Test_BatchCLossReductionObstacle_1:
  definition result.measure equals 9.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLossReductionObstacle_2:
  output result scope Batch_clossreductionobstacle.BatchCLossReductionObstacle
scope Test_BatchCLossReductionObstacle_2:
  definition result.measure equals 10.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLossReductionObstacle_3:
  output result scope Batch_clossreductionobstacle.BatchCLossReductionObstacle
scope Test_BatchCLossReductionObstacle_3:
  definition result.measure equals 10.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCLossReductionObstacle_4:
  output result scope Batch_clossreductionobstacle.BatchCLossReductionObstacle
scope Test_BatchCLossReductionObstacle_4:
  definition result.measure equals 10.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
