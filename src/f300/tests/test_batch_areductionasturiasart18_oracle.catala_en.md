> Using Batch_areductionasturiasart18

```catala
#[test]
declaration scope Oracle_BatchAReductionAsturiasArt18_1:
  output result scope Batch_areductionasturiasart18.BatchAReductionAsturiasArt18

scope Oracle_BatchAReductionAsturiasArt18_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt18_2:
  output result scope Batch_areductionasturiasart18.BatchAReductionAsturiasArt18

scope Oracle_BatchAReductionAsturiasArt18_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt18_3:
  output result scope Batch_areductionasturiasart18.BatchAReductionAsturiasArt18

scope Oracle_BatchAReductionAsturiasArt18_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $4.94

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt18_4:
  output result scope Batch_areductionasturiasart18.BatchAReductionAsturiasArt18

scope Oracle_BatchAReductionAsturiasArt18_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $4.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt18_5:
  output result scope Batch_areductionasturiasart18.BatchAReductionAsturiasArt18

scope Oracle_BatchAReductionAsturiasArt18_5:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
