> Using Batch_cdelegatedincreaselimit

```catala
#[test]
declaration scope Oracle_BatchCDelegatedIncreaseLimit_1:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit

scope Oracle_BatchCDelegatedIncreaseLimit_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDelegatedIncreaseLimit_2:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit

scope Oracle_BatchCDelegatedIncreaseLimit_2:
  definition result.measure equals 19.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDelegatedIncreaseLimit_3:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit

scope Oracle_BatchCDelegatedIncreaseLimit_3:
  definition result.measure equals 20.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDelegatedIncreaseLimit_4:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit

scope Oracle_BatchCDelegatedIncreaseLimit_4:
  definition result.measure equals 20.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCDelegatedIncreaseLimit_5:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit

scope Oracle_BatchCDelegatedIncreaseLimit_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
