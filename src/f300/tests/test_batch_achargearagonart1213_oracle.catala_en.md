> Using Batch_achargearagonart1213

```catala
#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_1:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_2:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_3:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $3.70

#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_4:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $3.00

#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_5:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_6:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_7:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchAChargeAragonArt1213_8:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213

scope Oracle_BatchAChargeAragonArt1213_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
