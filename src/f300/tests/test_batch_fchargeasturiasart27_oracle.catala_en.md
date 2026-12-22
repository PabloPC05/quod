> Using Batch_fchargeasturiasart27

```catala
#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_1:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_2:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_3:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $3.70

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_4:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $3.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_5:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_6:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_7:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt27_8:
  output result scope Batch_fchargeasturiasart27.BatchFChargeAsturiasArt27

scope Oracle_BatchFChargeAsturiasArt27_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
