> Using Batch_fchargeasturiasart35

```catala
#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_1:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_2:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_3:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $0.37

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_4:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $0.30

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_5:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_5:
  definition result.eligible_amount equals $4.99
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_6:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_6:
  definition result.eligible_amount equals $5.00
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_7:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_7:
  definition result.eligible_amount equals $5.01
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchFChargeAsturiasArt35_8:
  output result scope Batch_fchargeasturiasart35.BatchFChargeAsturiasArt35

scope Oracle_BatchFChargeAsturiasArt35_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
