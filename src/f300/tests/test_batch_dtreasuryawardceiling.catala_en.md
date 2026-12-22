> Using Batch_dtreasuryawardceiling

```catala
#[test]
declaration scope Test_BatchDTreasuryAwardCeiling_0:
  output result scope Batch_dtreasuryawardceiling.BatchDTreasuryAwardCeiling
scope Test_BatchDTreasuryAwardCeiling_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDTreasuryAwardCeiling_1:
  output result scope Batch_dtreasuryawardceiling.BatchDTreasuryAwardCeiling
scope Test_BatchDTreasuryAwardCeiling_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchDTreasuryAwardCeiling_2:
  output result scope Batch_dtreasuryawardceiling.BatchDTreasuryAwardCeiling
scope Test_BatchDTreasuryAwardCeiling_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.94
```

```catala
#[test]
declaration scope Test_BatchDTreasuryAwardCeiling_3:
  output result scope Batch_dtreasuryawardceiling.BatchDTreasuryAwardCeiling
scope Test_BatchDTreasuryAwardCeiling_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $83.33
```

```catala
#[test]
declaration scope Test_BatchDTreasuryAwardCeiling_4:
  output result scope Batch_dtreasuryawardceiling.BatchDTreasuryAwardCeiling
scope Test_BatchDTreasuryAwardCeiling_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
