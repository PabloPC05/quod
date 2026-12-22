> Using Batch_ctakeovervotingthreshold

```catala
#[test]
declaration scope Test_BatchCTakeoverVotingThreshold_0:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold
scope Test_BatchCTakeoverVotingThreshold_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCTakeoverVotingThreshold_1:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold
scope Test_BatchCTakeoverVotingThreshold_1:
  definition result.measure equals 69.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCTakeoverVotingThreshold_2:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold
scope Test_BatchCTakeoverVotingThreshold_2:
  definition result.measure equals 70.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCTakeoverVotingThreshold_3:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold
scope Test_BatchCTakeoverVotingThreshold_3:
  definition result.measure equals 70.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCTakeoverVotingThreshold_4:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold
scope Test_BatchCTakeoverVotingThreshold_4:
  definition result.measure equals 70.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
