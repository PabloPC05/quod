> Using Batch_fchargeasturiasart32

```catala
#[test]
declaration scope Oracle_BatchFChargeAsturiasArt32_1:
  output result scope Batch_fchargeasturiasart32.BatchFChargeAsturiasArt32

scope Oracle_BatchFChargeAsturiasArt32_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt32_2:
  output result scope Batch_fchargeasturiasart32.BatchFChargeAsturiasArt32

scope Oracle_BatchFChargeAsturiasArt32_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt32_3:
  output result scope Batch_fchargeasturiasart32.BatchFChargeAsturiasArt32

scope Oracle_BatchFChargeAsturiasArt32_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $4.94

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt32_4:
  output result scope Batch_fchargeasturiasart32.BatchFChargeAsturiasArt32

scope Oracle_BatchFChargeAsturiasArt32_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $4.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt32_5:
  output result scope Batch_fchargeasturiasart32.BatchFChargeAsturiasArt32

scope Oracle_BatchFChargeAsturiasArt32_5:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
