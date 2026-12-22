> Using Batch_dcardreportingexclusion

```catala
#[test]
declaration scope Test_BatchDCardReportingExclusion_0:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion
scope Test_BatchDCardReportingExclusion_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDCardReportingExclusion_1:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion
scope Test_BatchDCardReportingExclusion_1:
  definition result.measure equals $24999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDCardReportingExclusion_2:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion
scope Test_BatchDCardReportingExclusion_2:
  definition result.measure equals $25000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDCardReportingExclusion_3:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion
scope Test_BatchDCardReportingExclusion_3:
  definition result.measure equals $25000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDCardReportingExclusion_4:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion
scope Test_BatchDCardReportingExclusion_4:
  definition result.measure equals $25000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
