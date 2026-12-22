> Using Batch_cspecialmeetingquorum

```catala
#[test]
declaration scope Oracle_BatchCSpecialMeetingQuorum_1:
  output result scope Batch_cspecialmeetingquorum.BatchCSpecialMeetingQuorum

scope Oracle_BatchCSpecialMeetingQuorum_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSpecialMeetingQuorum_2:
  output result scope Batch_cspecialmeetingquorum.BatchCSpecialMeetingQuorum

scope Oracle_BatchCSpecialMeetingQuorum_2:
  definition result.measure equals 49.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSpecialMeetingQuorum_3:
  output result scope Batch_cspecialmeetingquorum.BatchCSpecialMeetingQuorum

scope Oracle_BatchCSpecialMeetingQuorum_3:
  definition result.measure equals 50.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCSpecialMeetingQuorum_4:
  output result scope Batch_cspecialmeetingquorum.BatchCSpecialMeetingQuorum

scope Oracle_BatchCSpecialMeetingQuorum_4:
  definition result.measure equals 50.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCSpecialMeetingQuorum_5:
  output result scope Batch_cspecialmeetingquorum.BatchCSpecialMeetingQuorum

scope Oracle_BatchCSpecialMeetingQuorum_5:
  definition result.measure equals 50.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
