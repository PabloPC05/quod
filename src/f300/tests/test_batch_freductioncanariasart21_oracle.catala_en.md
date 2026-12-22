> Using Batch_freductioncanariasart21

```catala
#[test]
declaration scope Oracle_BatchFReductionCanariasArt21_1:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21

scope Oracle_BatchFReductionCanariasArt21_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt21_2:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21

scope Oracle_BatchFReductionCanariasArt21_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFReductionCanariasArt21_3:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21

scope Oracle_BatchFReductionCanariasArt21_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $123.47

#[test]
declaration scope Oracle_BatchFReductionCanariasArt21_4:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21

scope Oracle_BatchFReductionCanariasArt21_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $100.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt21_5:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21

scope Oracle_BatchFReductionCanariasArt21_5:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
