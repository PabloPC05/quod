> Using Batch_eancillaryturnover

```catala
#[test]
declaration scope Oracle_BatchEAncillaryTurnover_1:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover

scope Oracle_BatchEAncillaryTurnover_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEAncillaryTurnover_2:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover

scope Oracle_BatchEAncillaryTurnover_2:
  definition result.measure equals 19.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEAncillaryTurnover_3:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover

scope Oracle_BatchEAncillaryTurnover_3:
  definition result.measure equals 20.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEAncillaryTurnover_4:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover

scope Oracle_BatchEAncillaryTurnover_4:
  definition result.measure equals 20.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEAncillaryTurnover_5:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover

scope Oracle_BatchEAncillaryTurnover_5:
  definition result.measure equals 20.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
