> Using Batch_areductionaragonart1312

```catala
#[test]
declaration scope Oracle_BatchAReductionAragonArt1312_1:
  output result scope Batch_areductionaragonart1312.BatchAReductionAragonArt1312

scope Oracle_BatchAReductionAragonArt1312_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAReductionAragonArt1312_2:
  output result scope Batch_areductionaragonart1312.BatchAReductionAragonArt1312

scope Oracle_BatchAReductionAragonArt1312_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAReductionAragonArt1312_3:
  output result scope Batch_areductionaragonart1312.BatchAReductionAragonArt1312

scope Oracle_BatchAReductionAragonArt1312_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $123.47

#[test]
declaration scope Oracle_BatchAReductionAragonArt1312_4:
  output result scope Batch_areductionaragonart1312.BatchAReductionAragonArt1312

scope Oracle_BatchAReductionAragonArt1312_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $100.00

#[test]
declaration scope Oracle_BatchAReductionAragonArt1312_5:
  output result scope Batch_areductionaragonart1312.BatchAReductionAragonArt1312

scope Oracle_BatchAReductionAragonArt1312_5:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
