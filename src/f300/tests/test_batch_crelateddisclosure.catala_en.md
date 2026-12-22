> Using Batch_crelateddisclosure

```catala
#[test]
declaration scope Test_BatchCRelatedDisclosure_0:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure
scope Test_BatchCRelatedDisclosure_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCRelatedDisclosure_1:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure
scope Test_BatchCRelatedDisclosure_1:
  definition result.measure equals 4.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCRelatedDisclosure_2:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure
scope Test_BatchCRelatedDisclosure_2:
  definition result.measure equals 5.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCRelatedDisclosure_3:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure
scope Test_BatchCRelatedDisclosure_3:
  definition result.measure equals 5.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCRelatedDisclosure_4:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure
scope Test_BatchCRelatedDisclosure_4:
  definition result.measure equals 5.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
