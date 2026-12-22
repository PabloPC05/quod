> Using Batch_dcounterpartyreportingthreshold

```catala
#[test]
declaration scope Oracle_BatchDCounterpartyReportingThreshold_1:
  output result scope Batch_dcounterpartyreportingthreshold.BatchDCounterpartyReportingThreshold

scope Oracle_BatchDCounterpartyReportingThreshold_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCounterpartyReportingThreshold_2:
  output result scope Batch_dcounterpartyreportingthreshold.BatchDCounterpartyReportingThreshold

scope Oracle_BatchDCounterpartyReportingThreshold_2:
  definition result.measure equals $3005.05
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCounterpartyReportingThreshold_3:
  output result scope Batch_dcounterpartyreportingthreshold.BatchDCounterpartyReportingThreshold

scope Oracle_BatchDCounterpartyReportingThreshold_3:
  definition result.measure equals $3005.06
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCounterpartyReportingThreshold_4:
  output result scope Batch_dcounterpartyreportingthreshold.BatchDCounterpartyReportingThreshold

scope Oracle_BatchDCounterpartyReportingThreshold_4:
  definition result.measure equals $3005.07
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCounterpartyReportingThreshold_5:
  output result scope Batch_dcounterpartyreportingthreshold.BatchDCounterpartyReportingThreshold

scope Oracle_BatchDCounterpartyReportingThreshold_5:
  definition result.measure equals $3005.07
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
