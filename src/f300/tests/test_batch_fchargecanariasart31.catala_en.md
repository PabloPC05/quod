> Using Batch_fchargecanariasart31

```catala
#[test]
declaration scope Test_BatchFChargeCanariasArt31_0:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31
scope Test_BatchFChargeCanariasArt31_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeCanariasArt31_1:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31
scope Test_BatchFChargeCanariasArt31_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeCanariasArt31_2:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31
scope Test_BatchFChargeCanariasArt31_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.08
```

```catala
#[test]
declaration scope Test_BatchFChargeCanariasArt31_3:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31
scope Test_BatchFChargeCanariasArt31_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $7.22
```

```catala
#[test]
declaration scope Test_BatchFChargeCanariasArt31_4:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31
scope Test_BatchFChargeCanariasArt31_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
