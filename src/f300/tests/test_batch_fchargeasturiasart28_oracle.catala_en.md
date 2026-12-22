> Using Batch_fchargeasturiasart28

```catala
#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_1:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_2:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_3:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $3.70

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_4:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $3.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_5:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_6:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_7:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt28_8:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28

scope Oracle_BatchFChargeAsturiasArt28_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
