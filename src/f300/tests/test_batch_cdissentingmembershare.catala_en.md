> Using Batch_cdissentingmembershare

```catala
#[test]
declaration scope Test_BatchCDissentingMemberShare_0:
  output result scope Batch_cdissentingmembershare.BatchCDissentingMemberShare
scope Test_BatchCDissentingMemberShare_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCDissentingMemberShare_1:
  output result scope Batch_cdissentingmembershare.BatchCDissentingMemberShare
scope Test_BatchCDissentingMemberShare_1:
  definition result.measure equals 4.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCDissentingMemberShare_2:
  output result scope Batch_cdissentingmembershare.BatchCDissentingMemberShare
scope Test_BatchCDissentingMemberShare_2:
  definition result.measure equals 5.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCDissentingMemberShare_3:
  output result scope Batch_cdissentingmembershare.BatchCDissentingMemberShare
scope Test_BatchCDissentingMemberShare_3:
  definition result.measure equals 5.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCDissentingMemberShare_4:
  output result scope Batch_cdissentingmembershare.BatchCDissentingMemberShare
scope Test_BatchCDissentingMemberShare_4:
  definition result.measure equals 5.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
