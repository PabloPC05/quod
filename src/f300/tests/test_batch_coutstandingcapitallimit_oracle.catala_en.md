> Using Batch_coutstandingcapitallimit

```catala
#[test]
declaration scope Oracle_BatchCOutstandingCapitalLimit_1:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit

scope Oracle_BatchCOutstandingCapitalLimit_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCOutstandingCapitalLimit_2:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit

scope Oracle_BatchCOutstandingCapitalLimit_2:
  definition result.measure equals 2.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCOutstandingCapitalLimit_3:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit

scope Oracle_BatchCOutstandingCapitalLimit_3:
  definition result.measure equals 3.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCOutstandingCapitalLimit_4:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit

scope Oracle_BatchCOutstandingCapitalLimit_4:
  definition result.measure equals 3.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCOutstandingCapitalLimit_5:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit

scope Oracle_BatchCOutstandingCapitalLimit_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
