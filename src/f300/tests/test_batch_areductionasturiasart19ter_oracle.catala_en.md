> Using Batch_areductionasturiasart19ter

```catala
#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_1:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_2:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_3:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $117.30

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_4:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $95.00

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_5:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.09

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_6:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.10

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_7:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.10

#[test]
declaration scope Oracle_BatchAReductionAsturiasArt19Ter_8:
  output result scope Batch_areductionasturiasart19ter.BatchAReductionAsturiasArt19Ter

scope Oracle_BatchAReductionAsturiasArt19Ter_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
