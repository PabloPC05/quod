> Using Batch_crelatedshareholder

```catala
#[test]
declaration scope Oracle_BatchCRelatedShareholder_1:
  output result scope Batch_crelatedshareholder.BatchCRelatedShareholder

scope Oracle_BatchCRelatedShareholder_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCRelatedShareholder_2:
  output result scope Batch_crelatedshareholder.BatchCRelatedShareholder

scope Oracle_BatchCRelatedShareholder_2:
  definition result.measure equals 9.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCRelatedShareholder_3:
  output result scope Batch_crelatedshareholder.BatchCRelatedShareholder

scope Oracle_BatchCRelatedShareholder_3:
  definition result.measure equals 10.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCRelatedShareholder_4:
  output result scope Batch_crelatedshareholder.BatchCRelatedShareholder

scope Oracle_BatchCRelatedShareholder_4:
  definition result.measure equals 10.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCRelatedShareholder_5:
  output result scope Batch_crelatedshareholder.BatchCRelatedShareholder

scope Oracle_BatchCRelatedShareholder_5:
  definition result.measure equals 10.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
