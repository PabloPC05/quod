> Using Batch_freductioncanariasart26ter

```catala
#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_1:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_2:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_3:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $104.95

#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_4:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $85.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_5:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.08

#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_6:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.09

#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_7:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.09

#[test]
declaration scope Oracle_BatchFReductionCanariasArt26Ter_8:
  output result scope Batch_freductioncanariasart26ter.BatchFReductionCanariasArt26Ter

scope Oracle_BatchFReductionCanariasArt26Ter_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
