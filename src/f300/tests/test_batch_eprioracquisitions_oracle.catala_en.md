> Using Batch_eprioracquisitions

```catala
#[test]
declaration scope Oracle_BatchEPriorAcquisitions_1:
  output result scope Batch_eprioracquisitions.BatchEPriorAcquisitions

scope Oracle_BatchEPriorAcquisitions_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEPriorAcquisitions_2:
  output result scope Batch_eprioracquisitions.BatchEPriorAcquisitions

scope Oracle_BatchEPriorAcquisitions_2:
  definition result.measure equals $9999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEPriorAcquisitions_3:
  output result scope Batch_eprioracquisitions.BatchEPriorAcquisitions

scope Oracle_BatchEPriorAcquisitions_3:
  definition result.measure equals $10000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEPriorAcquisitions_4:
  output result scope Batch_eprioracquisitions.BatchEPriorAcquisitions

scope Oracle_BatchEPriorAcquisitions_4:
  definition result.measure equals $10000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEPriorAcquisitions_5:
  output result scope Batch_eprioracquisitions.BatchEPriorAcquisitions

scope Oracle_BatchEPriorAcquisitions_5:
  definition result.measure equals $0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
