> Using Batch_badultchilddisability

```catala
#[test]
declaration scope Oracle_BatchBAdultChildDisability_1:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability

scope Oracle_BatchBAdultChildDisability_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBAdultChildDisability_2:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability

scope Oracle_BatchBAdultChildDisability_2:
  definition result.measure equals 32.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBAdultChildDisability_3:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability

scope Oracle_BatchBAdultChildDisability_3:
  definition result.measure equals 33.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBAdultChildDisability_4:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability

scope Oracle_BatchBAdultChildDisability_4:
  definition result.measure equals 33.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBAdultChildDisability_5:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability

scope Oracle_BatchBAdultChildDisability_5:
  definition result.measure equals 33.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
