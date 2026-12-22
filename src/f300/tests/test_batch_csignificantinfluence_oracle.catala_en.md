> Using Batch_csignificantinfluence

```catala
#[test]
declaration scope Oracle_BatchCSignificantInfluence_1:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence

scope Oracle_BatchCSignificantInfluence_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSignificantInfluence_2:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence

scope Oracle_BatchCSignificantInfluence_2:
  definition result.measure equals 9.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSignificantInfluence_3:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence

scope Oracle_BatchCSignificantInfluence_3:
  definition result.measure equals 10.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCSignificantInfluence_4:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence

scope Oracle_BatchCSignificantInfluence_4:
  definition result.measure equals 10.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCSignificantInfluence_5:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence

scope Oracle_BatchCSignificantInfluence_5:
  definition result.measure equals 10.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
