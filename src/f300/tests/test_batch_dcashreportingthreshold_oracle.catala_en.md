> Using Batch_dcashreportingthreshold

```catala
#[test]
declaration scope Oracle_BatchDCashReportingThreshold_1:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold

scope Oracle_BatchDCashReportingThreshold_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCashReportingThreshold_2:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold

scope Oracle_BatchDCashReportingThreshold_2:
  definition result.measure equals $5999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCashReportingThreshold_3:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold

scope Oracle_BatchDCashReportingThreshold_3:
  definition result.measure equals $6000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCashReportingThreshold_4:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold

scope Oracle_BatchDCashReportingThreshold_4:
  definition result.measure equals $6000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCashReportingThreshold_5:
  output result scope Batch_dcashreportingthreshold.BatchDCashReportingThreshold

scope Oracle_BatchDCashReportingThreshold_5:
  definition result.measure equals $6000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
