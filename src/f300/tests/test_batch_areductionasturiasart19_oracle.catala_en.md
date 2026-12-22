> Using Batch_areductionasturiasart19

```catala
#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19_1:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19

scope Oracle_BatchAReductionAsturiasArt19_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19_2:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19

scope Oracle_BatchAReductionAsturiasArt19_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19_3:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19

scope Oracle_BatchAReductionAsturiasArt19_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $4.94

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19_4:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19

scope Oracle_BatchAReductionAsturiasArt19_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $4.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19_5:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19

scope Oracle_BatchAReductionAsturiasArt19_5:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
