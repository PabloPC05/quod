> Using Batch_dforeignsecuritiesexclusion

```catala
#[test]
declaration scope Test_BatchDForeignSecuritiesExclusion_0:
  output result scope Batch_dforeignsecuritiesexclusion.BatchDForeignSecuritiesExclusion
scope Test_BatchDForeignSecuritiesExclusion_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDForeignSecuritiesExclusion_1:
  output result scope Batch_dforeignsecuritiesexclusion.BatchDForeignSecuritiesExclusion
scope Test_BatchDForeignSecuritiesExclusion_1:
  definition result.measure equals $49999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDForeignSecuritiesExclusion_2:
  output result scope Batch_dforeignsecuritiesexclusion.BatchDForeignSecuritiesExclusion
scope Test_BatchDForeignSecuritiesExclusion_2:
  definition result.measure equals $50000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDForeignSecuritiesExclusion_3:
  output result scope Batch_dforeignsecuritiesexclusion.BatchDForeignSecuritiesExclusion
scope Test_BatchDForeignSecuritiesExclusion_3:
  definition result.measure equals $50000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDForeignSecuritiesExclusion_4:
  output result scope Batch_dforeignsecuritiesexclusion.BatchDForeignSecuritiesExclusion
scope Test_BatchDForeignSecuritiesExclusion_4:
  definition result.measure equals $50000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
