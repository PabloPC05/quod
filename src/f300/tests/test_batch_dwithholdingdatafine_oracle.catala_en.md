> Using Batch_dwithholdingdatafine

```catala
#[test]
declaration scope Oracle_BatchDWithholdingDataFine_1:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDWithholdingDataFine_2:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDWithholdingDataFine_3:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $43.21

#[test]
declaration scope Oracle_BatchDWithholdingDataFine_4:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $35.00

#[test]
declaration scope Oracle_BatchDWithholdingDataFine_5:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.03

#[test]
declaration scope Oracle_BatchDWithholdingDataFine_6:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchDWithholdingDataFine_7:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchDWithholdingDataFine_8:
  output result scope Batch_dwithholdingdatafine.BatchDWithholdingDataFine

scope Oracle_BatchDWithholdingDataFine_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
