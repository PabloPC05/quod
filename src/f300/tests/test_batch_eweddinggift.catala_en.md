> Using Batch_eweddinggift

```catala
#[test]
declaration scope Test_BatchEWeddingGift_0:
  output result scope Batch_eweddinggift.BatchEWeddingGift
scope Test_BatchEWeddingGift_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEWeddingGift_1:
  output result scope Batch_eweddinggift.BatchEWeddingGift
scope Test_BatchEWeddingGift_1:
  definition result.measure equals $199.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEWeddingGift_2:
  output result scope Batch_eweddinggift.BatchEWeddingGift
scope Test_BatchEWeddingGift_2:
  definition result.measure equals $200.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEWeddingGift_3:
  output result scope Batch_eweddinggift.BatchEWeddingGift
scope Test_BatchEWeddingGift_3:
  definition result.measure equals $200.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEWeddingGift_4:
  output result scope Batch_eweddinggift.BatchEWeddingGift
scope Test_BatchEWeddingGift_4:
  definition result.measure equals $200.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
