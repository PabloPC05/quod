> Using Batch_dcashreportingthreshold

```catala
#[test]
declaration scope Test_BatchDCashReportingThreshold_0:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold
scope Test_BatchDCashReportingThreshold_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDCashReportingThreshold_1:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold
scope Test_BatchDCashReportingThreshold_1:
  definition result.measure equals $5999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDCashReportingThreshold_2:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold
scope Test_BatchDCashReportingThreshold_2:
  definition result.measure equals $6000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDCashReportingThreshold_3:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold
scope Test_BatchDCashReportingThreshold_3:
  definition result.measure equals $6000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDCashReportingThreshold_4:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold
scope Test_BatchDCashReportingThreshold_4:
  definition result.measure equals $6000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
