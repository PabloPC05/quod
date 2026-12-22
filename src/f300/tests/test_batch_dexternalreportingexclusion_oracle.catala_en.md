> Using Batch_dexternalreportingexclusion

```catala
#[test]
declaration scope Oracle_BatchDExternalReportingExclusion_1:
  output result scope Batch_dexternalreportingexclusion.BatchDExternalReportingExclusion

scope Oracle_BatchDExternalReportingExclusion_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDExternalReportingExclusion_2:
  output result scope Batch_dexternalreportingexclusion.BatchDExternalReportingExclusion

scope Oracle_BatchDExternalReportingExclusion_2:
  definition result.measure equals $3005.05
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDExternalReportingExclusion_3:
  output result scope Batch_dexternalreportingexclusion.BatchDExternalReportingExclusion

scope Oracle_BatchDExternalReportingExclusion_3:
  definition result.measure equals $3005.06
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDExternalReportingExclusion_4:
  output result scope Batch_dexternalreportingexclusion.BatchDExternalReportingExclusion

scope Oracle_BatchDExternalReportingExclusion_4:
  definition result.measure equals $3005.07
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDExternalReportingExclusion_5:
  output result scope Batch_dexternalreportingexclusion.BatchDExternalReportingExclusion

scope Oracle_BatchDExternalReportingExclusion_5:
  definition result.measure equals $0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
