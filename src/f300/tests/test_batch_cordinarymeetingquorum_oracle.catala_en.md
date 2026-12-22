> Using Batch_cordinarymeetingquorum

```catala
#[test]
declaration scope Oracle_BatchCOrdinaryMeetingQuorum_1:
  output result scope Batch_cordinarymeetingquorum.BatchCOrdinaryMeetingQuorum

scope Oracle_BatchCOrdinaryMeetingQuorum_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCOrdinaryMeetingQuorum_2:
  output result scope Batch_cordinarymeetingquorum.BatchCOrdinaryMeetingQuorum

scope Oracle_BatchCOrdinaryMeetingQuorum_2:
  definition result.measure equals 24.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCOrdinaryMeetingQuorum_3:
  output result scope Batch_cordinarymeetingquorum.BatchCOrdinaryMeetingQuorum

scope Oracle_BatchCOrdinaryMeetingQuorum_3:
  definition result.measure equals 25.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCOrdinaryMeetingQuorum_4:
  output result scope Batch_cordinarymeetingquorum.BatchCOrdinaryMeetingQuorum

scope Oracle_BatchCOrdinaryMeetingQuorum_4:
  definition result.measure equals 25.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCOrdinaryMeetingQuorum_5:
  output result scope Batch_cordinarymeetingquorum.BatchCOrdinaryMeetingQuorum

scope Oracle_BatchCOrdinaryMeetingQuorum_5:
  definition result.measure equals 25.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
