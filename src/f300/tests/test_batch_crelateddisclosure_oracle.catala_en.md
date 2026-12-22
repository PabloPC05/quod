> Using Batch_crelateddisclosure

```catala
#[test]
declaration scope Oracle_BatchCRelatedDisclosure_1:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure

scope Oracle_BatchCRelatedDisclosure_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCRelatedDisclosure_2:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure

scope Oracle_BatchCRelatedDisclosure_2:
  definition result.measure equals 4.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCRelatedDisclosure_3:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure

scope Oracle_BatchCRelatedDisclosure_3:
  definition result.measure equals 5.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCRelatedDisclosure_4:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure

scope Oracle_BatchCRelatedDisclosure_4:
  definition result.measure equals 5.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCRelatedDisclosure_5:
  output result scope Batch_crelateddisclosure.BatchCRelatedDisclosure

scope Oracle_BatchCRelatedDisclosure_5:
  definition result.measure equals 5.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
