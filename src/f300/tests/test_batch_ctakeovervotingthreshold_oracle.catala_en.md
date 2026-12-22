> Using Batch_ctakeovervotingthreshold

```catala
#[test]
declaration scope Oracle_BatchCTakeoverVotingThreshold_1:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold

scope Oracle_BatchCTakeoverVotingThreshold_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCTakeoverVotingThreshold_2:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold

scope Oracle_BatchCTakeoverVotingThreshold_2:
  definition result.measure equals 69.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCTakeoverVotingThreshold_3:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold

scope Oracle_BatchCTakeoverVotingThreshold_3:
  definition result.measure equals 70.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCTakeoverVotingThreshold_4:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold

scope Oracle_BatchCTakeoverVotingThreshold_4:
  definition result.measure equals 70.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCTakeoverVotingThreshold_5:
  output result scope Batch_ctakeovervotingthreshold.BatchCTakeoverVotingThreshold

scope Oracle_BatchCTakeoverVotingThreshold_5:
  definition result.measure equals 70.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
