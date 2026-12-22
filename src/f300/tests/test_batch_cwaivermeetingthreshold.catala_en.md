> Using Batch_cwaivermeetingthreshold

```catala
#[test]
declaration scope Test_BatchCWaiverMeetingThreshold_0:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold
scope Test_BatchCWaiverMeetingThreshold_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCWaiverMeetingThreshold_1:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold
scope Test_BatchCWaiverMeetingThreshold_1:
  definition result.measure equals 9.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCWaiverMeetingThreshold_2:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold
scope Test_BatchCWaiverMeetingThreshold_2:
  definition result.measure equals 10.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCWaiverMeetingThreshold_3:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold
scope Test_BatchCWaiverMeetingThreshold_3:
  definition result.measure equals 10.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCWaiverMeetingThreshold_4:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold
scope Test_BatchCWaiverMeetingThreshold_4:
  definition result.measure equals 10.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
