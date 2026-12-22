> Using Batch_cwaivermeetingthreshold

```catala
#[test]
declaration scope Oracle_BatchCWaiverMeetingThreshold_1:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold

scope Oracle_BatchCWaiverMeetingThreshold_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCWaiverMeetingThreshold_2:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold

scope Oracle_BatchCWaiverMeetingThreshold_2:
  definition result.measure equals 9.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCWaiverMeetingThreshold_3:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold

scope Oracle_BatchCWaiverMeetingThreshold_3:
  definition result.measure equals 10.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCWaiverMeetingThreshold_4:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold

scope Oracle_BatchCWaiverMeetingThreshold_4:
  definition result.measure equals 10.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCWaiverMeetingThreshold_5:
  output result scope Batch_cwaivermeetingthreshold.BatchCWaiverMeetingThreshold

scope Oracle_BatchCWaiverMeetingThreshold_5:
  definition result.measure equals 10.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
