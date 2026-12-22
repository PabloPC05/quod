> Using Batch_dcardreportingexclusion

```catala
#[test]
declaration scope Oracle_BatchDCardReportingExclusion_1:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion

scope Oracle_BatchDCardReportingExclusion_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCardReportingExclusion_2:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion

scope Oracle_BatchDCardReportingExclusion_2:
  definition result.measure equals $24999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCardReportingExclusion_3:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion

scope Oracle_BatchDCardReportingExclusion_3:
  definition result.measure equals $25000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCardReportingExclusion_4:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion

scope Oracle_BatchDCardReportingExclusion_4:
  definition result.measure equals $25000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCardReportingExclusion_5:
  output result scope Batch_dcardreportingexclusion.BatchDCardReportingExclusion

scope Oracle_BatchDCardReportingExclusion_5:
  definition result.measure equals $0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
