> Using Batch_boccupationalfundtransfer

```catala
#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_1:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_2:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_3:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $6.17

#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_4:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $5.00

#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_5:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_6:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_7:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBOccupationalFundTransfer_8:
  output result scope Batch_boccupationalfundtransfer.BatchBOccupationalFundTransfer

scope Oracle_BatchBOccupationalFundTransfer_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
