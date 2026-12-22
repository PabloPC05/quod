> Using Batch_freductioncanariasart24

```catala
#[test]
declaration scope Oracle_BatchFReductionCanariasArt24_1:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24

scope Oracle_BatchFReductionCanariasArt24_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt24_2:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24

scope Oracle_BatchFReductionCanariasArt24_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFReductionCanariasArt24_3:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24

scope Oracle_BatchFReductionCanariasArt24_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $61.74

#[test]
declaration scope Oracle_BatchFReductionCanariasArt24_4:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24

scope Oracle_BatchFReductionCanariasArt24_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $50.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt24_5:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24

scope Oracle_BatchFReductionCanariasArt24_5:
  definition result.eligible_amount equals $0.02
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFReductionCanariasArt24_6:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24

scope Oracle_BatchFReductionCanariasArt24_6:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
