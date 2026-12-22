> Using Batch_freductioncanariasart23

```catala
#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_1:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_2:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_3:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $119.77

#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_4:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $97.00

#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_5:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.48

#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_6:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.49

#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_7:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.49

#[test]
declaration scope Oracle_BatchFReductionCanariasArt23_8:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23

scope Oracle_BatchFReductionCanariasArt23_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
