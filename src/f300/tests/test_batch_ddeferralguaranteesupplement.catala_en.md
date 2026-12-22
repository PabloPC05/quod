> Using Batch_ddeferralguaranteesupplement

```catala
#[test]
declaration scope Test_BatchDDeferralGuaranteeSupplement_0:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement
scope Test_BatchDDeferralGuaranteeSupplement_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDDeferralGuaranteeSupplement_1:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement
scope Test_BatchDDeferralGuaranteeSupplement_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDDeferralGuaranteeSupplement_2:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement
scope Test_BatchDDeferralGuaranteeSupplement_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.31
```

```catala
#[test]
declaration scope Test_BatchDDeferralGuaranteeSupplement_3:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement
scope Test_BatchDDeferralGuaranteeSupplement_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $27.78
```

```catala
#[test]
declaration scope Test_BatchDDeferralGuaranteeSupplement_4:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement
scope Test_BatchDDeferralGuaranteeSupplement_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
