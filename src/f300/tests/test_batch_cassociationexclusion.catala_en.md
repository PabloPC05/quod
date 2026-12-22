> Using Batch_cassociationexclusion

```catala
#[test]
declaration scope Test_BatchCAssociationExclusion_0:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion
scope Test_BatchCAssociationExclusion_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCAssociationExclusion_1:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion
scope Test_BatchCAssociationExclusion_1:
  definition result.measure equals 0.4900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCAssociationExclusion_2:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion
scope Test_BatchCAssociationExclusion_2:
  definition result.measure equals 0.5000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCAssociationExclusion_3:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion
scope Test_BatchCAssociationExclusion_3:
  definition result.measure equals 0.5100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCAssociationExclusion_4:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion
scope Test_BatchCAssociationExclusion_4:
  definition result.measure equals 0.5100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
