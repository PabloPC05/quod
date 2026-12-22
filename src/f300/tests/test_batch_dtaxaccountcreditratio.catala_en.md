> Using Batch_dtaxaccountcreditratio

```catala
#[test]
declaration scope Test_BatchDTaxAccountCreditRatio_0:
  output result scope Batch_dtaxaccountcreditratio.BatchDTaxAccountCreditRatio
scope Test_BatchDTaxAccountCreditRatio_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDTaxAccountCreditRatio_1:
  output result scope Batch_dtaxaccountcreditratio.BatchDTaxAccountCreditRatio
scope Test_BatchDTaxAccountCreditRatio_1:
  definition result.measure equals 39.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDTaxAccountCreditRatio_2:
  output result scope Batch_dtaxaccountcreditratio.BatchDTaxAccountCreditRatio
scope Test_BatchDTaxAccountCreditRatio_2:
  definition result.measure equals 40.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDTaxAccountCreditRatio_3:
  output result scope Batch_dtaxaccountcreditratio.BatchDTaxAccountCreditRatio
scope Test_BatchDTaxAccountCreditRatio_3:
  definition result.measure equals 40.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDTaxAccountCreditRatio_4:
  output result scope Batch_dtaxaccountcreditratio.BatchDTaxAccountCreditRatio
scope Test_BatchDTaxAccountCreditRatio_4:
  definition result.measure equals 40.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
